#!/bin/bash

GIMP=${GIMP:-gimp-console-3.0}

FORMATS=(
    ani avif bmp cel cur data dcm dds eps exr ff fits fli gbr gif gih h hdr
    heif html icns ico jpg jxl ora pam pat pbm pcx pdf pfm pgm pix png pnm
    ppm ps psd qoi ras sgi tga tif txt webp xbm xmc xpm xwd
)

status=0

cd "$(dirname "$0")" || exit 1

require() {

    local bin
    if bin=$(command -v "$1"); then
        echo "$1 found at: $bin"
    else
        echo "$1 is required but was not found" >&2
        exit 1
    fi

}

projects() {

    find scripts -mindepth 1 -maxdepth 1 -type d ! -name __pycache__ -printf '%f\n' | sort

}

output() {

    case "$2" in
        xcf) echo "xcf/$1.xcf" ;;
        *) echo "build/$1.$2" ;;
    esac

}

run() {

    local script file
    script="export$2"
    [ "$2" = "xcf" ] && script="savexcf"
    file=$(output "$1" "$2")

    if [ -e "$file" ]; then
        echo "Skipping $file (already exists)"
        return
    fi

    # -i: no user interface, -d: no brushes, gradients, palettes, patterns,
    # -f: no fonts, -s: no splash, -n: never hand the batch over to a running GIMP
    PROJECT="$1" PYTHONPATH=scripts "$GIMP" -i -d -f -s -n -c \
        --batch-interpreter=python-fu-eval -b - --quit < "scripts/$script.py" || {
        echo "FAILED: $script for $1" >&2
        status=1
    }

}

remove() {

    local file
    file=$(output "$1" "$2")

    if [ -e "$file" ]; then
        rm -f "$file"
        echo "Removed $file"
    fi

}

process() {

    local format formats=("$2")
    [ "$2" = "all" ] && formats=("${FORMATS[@]}" xcf)

    for format in "${formats[@]}"; do
        case "$3" in
            run) run "$1" "$format" ;;
            remove) remove "$1" "$format" ;;
        esac
    done

}

clean() {

    find . -type d -name __pycache__ -prune -exec rm -rf {} +
    rm -rf build xcf .cache .config .ruff_cache

}

taken() {

    # needs python3; without it every name passes
    command -v python3 > /dev/null || return 1
    python3 -I -c '
import importlib.util, keyword, sys
name = sys.argv[1]
sys.path.append("scripts")
spec = importlib.util.find_spec(name)
# a folder without __init__.py has no origin and takes no name
sys.exit(0 if keyword.iskeyword(name) or spec and spec.origin else 1)
' "$1"

}

new() {

    # the part of the folder name after its last hyphen is the module and the
    # function, so it must be a Python name that no other module has
    local LC_ALL=C dir="scripts/$1" folder=$1 name
    name=${folder##*-}

    if ! [[ "$folder" =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ && "$name" =~ ^[A-Za-z][A-Za-z0-9_]*$ ]]; then
        echo "Bad project name: $1 (use letters, digits, _ and -, and a Python name after the last -)" >&2
        exit 1
    fi

    case "$1" in
        all|clean|new)
            echo "Bad project name: $1 is a command" >&2
            exit 1
            ;;
    esac

    # the names the template uses itself
    case "$name" in
        add_*|CENTER_X|CENTER_Y|Gegl|Gimp|HEIGHT|RADIUS|WIDTH)
            echo "Bad project name: the template uses $name" >&2
            exit 1
            ;;
    esac

    if taken "$name"; then
        echo "Bad project name: $name is a Python keyword or another module" >&2
        exit 1
    fi

    if [ -e "$dir" ]; then
        echo "$dir already exists" >&2
        exit 1
    fi

    mkdir "$dir" || exit 1

    cat << EOF > "$dir/$name.py"
import gi

gi.require_version("Gimp", "3.0")
gi.require_version("Gegl", "0.4")

from gi.repository import Gegl, Gimp

WIDTH = 1920
HEIGHT = 1080
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
RADIUS = 300


def add_layer(image, name):
    layer = Gimp.Layer.new(image, name, WIDTH, HEIGHT,
                           Gimp.ImageType.RGBA_IMAGE, 100.0,
                           Gimp.LayerMode.NORMAL)
    image.insert_layer(layer, None, 0)
    return layer


def add_sky(image):
    sky = add_layer(image, "Sky")
    Gimp.context_set_foreground(Gegl.Color.new("#14213d"))
    Gimp.context_set_background(Gegl.Color.new("#3a6ea5"))
    Gimp.context_set_gradient_fg_bg_rgb()
    sky.edit_gradient_fill(Gimp.GradientType.LINEAR, 0.0, False, 1, 0.0, True,
                           0, 0, 0, HEIGHT)


def add_circle(image):
    circle = add_layer(image, "Circle")
    image.select_ellipse(Gimp.ChannelOps.REPLACE, CENTER_X - RADIUS,
                         CENTER_Y - RADIUS, 2 * RADIUS, 2 * RADIUS)
    Gimp.context_set_foreground(Gegl.Color.new("#fca311"))
    circle.edit_fill(Gimp.FillType.FOREGROUND)
    Gimp.Selection.none(image)


def $name():
    image = Gimp.Image.new(WIDTH, HEIGHT, Gimp.ImageBaseType.RGB)
    Gimp.context_set_antialias(True)
    Gimp.context_set_feather(False)
    add_sky(image)
    add_circle(image)
    return image
EOF

    echo "Created $dir/$name.py"
    echo "Build it with: $0 $1 png"

}

usage() {

    local IFS="|"
    echo "You should use: $0 clean" >&2
    echo "            or: $0 new <project>" >&2
    echo "            or: $0 {all|<project>} {all|xcf|${FORMATS[*]}}" >&2
    echo "            or: $0 {all|<project>} clean" >&2
    echo "            or: $0 {all|<project>} {xcf|${FORMATS[*]}} clean" >&2
    echo "Projects: $(projects | head | paste -sd'\n')" >&2
    exit 1

}

valid_format() {

    local format
    [ "$1" = "all" ] || [ "$1" = "xcf" ] && return 0
    for format in "${FORMATS[@]}"; do
        [ "$1" = "$format" ] && return 0
    done
    return 1

}

[ "$1" = "clean" ] && [ $# -eq 1 ] && { clean; exit; }
[ "$1" = "new" ] && [ $# -eq 2 ] && { new "$2"; exit; }

if [ $# -eq 2 ] && [ "$2" = "clean" ]; then
    format="all"
    action="remove"
elif [ $# -eq 3 ] && [ "$3" = "clean" ]; then
    format="$2"
    action="remove"
elif [ $# -eq 2 ]; then
    format="$2"
    action="run"
else
    usage
fi

valid_format "$format" || usage

if [ "$1" = "all" ]; then
    mapfile -t targets < <(projects)
elif [ -d "scripts/$1" ]; then
    targets=("$1")
else
    usage
fi

[ "$action" = "run" ] && require "$GIMP"

for project in "${targets[@]}"; do
    process "$project" "$format" "$action"
done

exit "$status"
