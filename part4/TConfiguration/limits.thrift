namespace py limits
namespace go limits

struct Sample {
  1: required string note
  2: required list<i32> values
  3: optional list<Sample> children
}

service Decoder {
  i32 count_values(1: required Sample sample)
}
