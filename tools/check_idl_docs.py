"""Generate and verify the observing queue documentation."""

from lesson_runner import ROOT, build


def build_idl_docs(directory):
    build(directory, "thrift", "--gen", "markdown", "--gen", "mmd:exceptions", "observatory.thrift")


def check_idl_docs(directory):
    outputs = {
        "gen-markdown/index.md": ("observatory.md#service-queueeditor",),
        "gen-markdown/observatory.md": (
            "#### Function: QueueReader.get",
            "| `id` | The identifier returned by enqueue. |",
            "| **Returns** `Observation` | The queued observation and its original request. |",
            "> throws [```ObservationNotFound```](#exception-observationnotfound)",
        ),
        "gen-mmd/observatory.mmd": (
            "classDiagram",
            "ObservationRequest --> Target : target",
            "QueueEditor --|> QueueReader",
            "QueueEditor ..> ObservationNotFound",
        ),
    }
    for filename, fragments in outputs.items():
        contents = (ROOT / directory / filename).read_text(encoding="utf-8")
        for fragment in fragments:
            if fragment not in contents:
                raise RuntimeError(f"{filename} is missing {fragment!r}")
