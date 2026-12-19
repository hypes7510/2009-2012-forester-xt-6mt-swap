enum class EPersistenceHasResult {
    Empty = 0,
    Exists = 1,
    Corrupt = 2,
    Restored = 3,
    Unknown = 4,
    EPersistenceHasResult_MAX = 5,
};

enum class EPersistenceLoadResult {
    Success = 0,
    DoesNotExist = 1,
    Corrupt = 2,
    Restored = 3,
    TooNew = 4,
    Unknown = 5,
    EPersistenceLoadResult_MAX = 6,
};

enum class EPersistenceSaveResult {
    Success = 0,
    Disabled = 1,
    Busy = 2,
    Unknown = 3,
    EPersistenceSaveResult_MAX = 4,
};

