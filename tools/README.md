# ThriftBook tools

- `install-thrift.sh [prefix]` builds the pinned Thrift compiler and native
  libraries and installs the matching browser, Perl, and Haxe runtime sources.
- `check.py` lists, builds, and verifies lessons. Run `make examples`,
  `make check-example EXAMPLE=evolution`, or `make check-all` from the root.
  `lesson_runner.py` starts and stops servers and assigns their check ports.
- `build-image.sh [image]` builds the development image with Podman, refreshes
  the Trivy databases, and scans the image archive and the unpacked filesystem.
- `thrift.lang` provides Thrift IDL highlighting for GtkSourceView editors.

To install the highlighting for GtkSourceView 5 as the current user, run the
following from the repository root.

```sh
install -Dm644 tools/thrift.lang \
  "${XDG_DATA_HOME:-$HOME/.local/share}/gtksourceview-5/language-specs/thrift.lang"
```

The same language definition works with GtkSourceView 3 and 4. Change the
version in the directory name to match the editor. [GtkSourceView language definition guide](https://gnome.pages.gitlab.gnome.org/gtksourceview/gtksourceview5/lang-intro.html)
