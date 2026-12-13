# Generate Markdown and Mermaid from Thrift IDL

The [observing queue IDL](observatory.thrift) describes a telescope request
queue. It includes a constant, a typedef, an enum, a union, structs with
required and optional fields, a declared exception, and two services linked
by `extends`. Both generators use that same source file.

## Generate both outputs

Install [Apache Thrift 0.25.0](../../README.md#install-apache-thrift-on-ubuntu-2404).
From the repository root, run the compiler with both generators enabled.

```sh
cd part4/idl-docs
thrift --gen markdown --gen mmd:exceptions observatory.thrift
```

Open `gen-markdown/index.md` in a Markdown preview and follow the links into
`gen-markdown/observatory.md`. The module page includes field IDs,
requiredness, defaults, documentation comments, service signatures, and
declared exceptions. Find `QueueReader.get` to see how `@param` and `@return`
comments become a table. Thrift uses ` - ` between the name or type and its
description. The `markdown:suffix=<ext>` option changes the output extension,
and `markdown:noescape` leaves HTML in documentation comments unescaped.

Open `gen-mmd/observatory.mmd` in a Mermaid preview, or paste its contents into
a `mermaid` code block in a Markdown viewer that supports Mermaid. The diagram
labels declarations such as `Target` (`union`) and `QueueEditor` (`service`).
`ObservationRequest` points to `Target` through its `target` field, and
`QueueEditor` has an inheritance arrow to `QueueReader`. The `exceptions`
option adds dashed dependencies from the services to `ObservationNotFound`.
With plain `--gen mmd`, the exception type still appears and the dashed
dependencies are omitted. Constants and default values appear in the Markdown
reference. [Mermaid class diagram syntax](https://mermaid.js.org/syntax/classDiagram.html)

## Automated build and verification

From the repository root, run the named build and check.

```sh
make build-example EXAMPLE=idl-docs
make check-example EXAMPLE=idl-docs
```

The check generates both formats and verifies the Markdown index and function
documentation, plus the diagram's field, inheritance, and exception edges.
`make check-all` includes this lesson in CI.
