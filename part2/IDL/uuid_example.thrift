namespace * recording_catalog

/**
 * A UUID (universally unique identifier) has 128 bits. Its text form has
 * 32 hexadecimal digits in groups of 8-4-4-4-12, for 36 characters including
 * hyphens. In the UUIDv4 example, 919108f7-52d1-4320-9bac-f847db4148a8,
 * the 4 at the start of the third group is the version. The first two bits
 * of the 9 at the start of the fourth group are the RFC 9562 variant bits.
 *
 * The Binary and Compact protocols write each UUID as 16 bytes in network
 * byte order with no length prefix. The JSON protocol writes the
 * hyphenated form as a string, which takes 38 bytes including the quotes.
 *
 * Thrift 0.25.0 maps uuid to these application types:
 *   - C++ uses apache::thrift::TUuid
 *   - Java uses java.util.UUID
 *   - C# uses System.Guid
 *   - Python uses uuid.UUID
 *   - Go uses thrift.Tuuid ([16]byte)
 *   - Rust uses uuid::Uuid
 *   - Node.js uses a hyphenated string
 *   - TypeScript declarations alias hyphenated string as uuid
 *
 * The application supplies the ID. To start with an existing text value,
 * use uuid.UUID(text) in Python, UUID.fromString(text) in Java, or
 * thrift.ParseTuuid(text) in Go.
 */
 
struct Recording {
    /** The catalog assigns this ID once and keeps it when the title changes. */
    1: required uuid recording_id
    2: string title
}

exception RecordingNotFound {
    1: required uuid recording_id
}

service RecordingCatalog {
    Recording getRecording(1: uuid recording_id)
        throws (1: RecordingNotFound missing)
}
