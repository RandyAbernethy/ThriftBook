/** An observing queue records where to point a telescope and what to capture. */
namespace * observatory

/** Default number of entries returned when listing the queue. */
const i32 DEFAULT_PAGE_SIZE = 25

/** Stable identifier assigned when a request enters the queue. */
typedef i64 ObservationId

/** The spectral band used for an observation. */
enum Band {
  OPTICAL = 1,
  INFRARED = 2,
  RADIO = 3
}

/** A fixed sky position in degrees. */
struct SkyPosition {
  1: required double right_ascension
  2: required double declination
}

/** Select a catalog entry or provide coordinates directly. */
union Target {
  1: string catalog_name
  2: SkyPosition position
}

/** The settings and notes for a proposed observation. */
struct ObservationRequest {
  1: required Target target
  /** Integration time for one exposure. */
  2: required i32 exposure_seconds
  3: optional Band band = Band.OPTICAL
  4: optional set<string> tags
}

/** A request that has been entered into the queue. */
struct Observation {
  1: required ObservationId id
  2: required ObservationRequest request
}

/** The queue has no observation with the requested ID. */
exception ObservationNotFound {
  1: required ObservationId id
}

/** Read observations from the queue. */
service QueueReader {
  /**
   * Fetch an observation by its ID.
   * @param id - The identifier returned by enqueue.
   * @return Observation - The queued observation and its original request.
   */
  Observation get(1: ObservationId id) throws (1: ObservationNotFound missing)

  /** Return the newest entries first. */
  list<Observation> recent(1: i32 limit = DEFAULT_PAGE_SIZE)
}

/** Add or remove entries as well as reading the queue. */
service QueueEditor extends QueueReader {
  /** Add an observation and return the assigned ID. */
  ObservationId enqueue(1: ObservationRequest request)

  /** Remove an existing observation from the queue. */
  void cancel(1: ObservationId id) throws (1: ObservationNotFound missing)
}
