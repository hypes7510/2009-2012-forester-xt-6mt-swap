enum class EAnalogCursorMovementMode {
    Direct = 0,
    Accelerated = 1,
    EAnalogCursorMovementMode_MAX = 2,
};

enum class EAnalogCursorSnapState {
    None = 0,
    Requested = 1,
    InProgress = 2,
    Finishing = 3,
    EAnalogCursorSnapState_MAX = 4,
};

enum class EBROptionCategory {
    Damage = 0,
    Util = 1,
    Defense = 2,
    None = 3,
    EBROptionCategory_MAX = 4,
};

enum class EBoardLayout {
    None = 0,
    Default = 1,
    GameStart = 2,
    EBoardLayout_MAX = 3,
};

enum class EBoardUser {
    None = 0,
    Player = 1,
    Opponent = 2,
    EBoardUser_MAX = 3,
};

enum class EBuildupMethod {
    Damage = 0,
    DamageScaled = 1,
    DamageCurve = 2,
    Set = 3,
    BuildupCurve = 4,
    HealthPercentCurve = 5,
    EBuildupMethod_MAX = 6,
};

enum class ECursorOverrideState {
    None = 0,
    Active = 1,
    Inactive = 2,
    ECursorOverrideState_MAX = 3,
};

enum class ECursorPanelType {
    Friction = 0,
    Gravity = 1,
    ECursorPanelType_MAX = 2,
};

enum class EDialogTravelLock {
    None = 0,
    Menu = 1,
    Dialog = 2,
    TravelMenu = 3,
    QuestSelectMenu = 4,
    EDialogTravelLock_MAX = 5,
};

enum class EExceptionType {
    None = 0,
    Add = 1,
    Remove = 2,
    EExceptionType_MAX = 3,
};

enum class EGamePingType {
    Location = 0,
    Item = 1,
    PrimaryAmmo = 2,
    SecondaryAmmo = 3,
    Quest = 4,
    Friendly = 5,
    Enemy = 6,
    Checkpoint = 7,
    EGamePingType_MAX = 8,
};

enum class EGender {
    Male = 0,
    Female = 1,
    EGender_MAX = 2,
};

enum class EGenerationType {
    TargetPlayerOnly = 0,
    SharedItems = 1,
    SharedAll = 2,
    IndividualRollsPerPlayer = 3,
    EGenerationType_MAX = 4,
};

enum class EGunObstructionTypes {
    Default = 0,
    Extent = 1,
    Crouching = 2,
    CrouchExtent = 3,
    EGunObstructionTypes_MAX = 4,
};

enum class ELadderDirection {
    EVERYWHERE = 0,
    ABOVE_ONLY = 1,
    BELOW_ONLY = 2,
    ELadderDirection_MAX = 3,
};

enum class ELastHostType {
    FriendsOnly = 0,
    Public = 1,
    Offline = 2,
    ELastHostType_MAX = 3,
};

enum class ELoreTextMode {
    None = 0,
    Normal = 1,
    Alternate = 2,
    ELoreTextMode_MAX = 3,
};

enum class EMatchmakingPlatform {
    Steam = 1,
    Epic = 2,
    XBox = 4,
    Playstation = 8,
    Windows = 16,
    EMatchmakingPlatform_MAX = 17,
};

enum class EModActiveState {
    NotActive = 0,
    ActiveAction = 1,
    ActiveWeaponMode = 2,
    EModActiveState_MAX = 3,
};

enum class EModInputMode {
    Press = 0,
    Release = 1,
    QuickReleaseAndHold = 2,
    EModInputMode_MAX = 3,
};

enum class ENetGameMode {
    SinglePlayer = 0,
    HostPublic = 1,
    HostFriends = 2,
    Join = 3,
    ENetGameMode_MAX = 4,
};

enum class EPIESelectionGender {
    Male = 0,
    Female = 1,
    Random = 2,
    None = 3,
    EPIESelectionGender_MAX = 4,
};

enum class EPingGenerationResult {
    Success = 0,
    PingMuted = 1,
    GenericFailure = 2,
    EPingGenerationResult_MAX = 3,
};

enum class EPingSubRequestType {
    PrimaryAmmo = 0,
    SecondaryAmmo = 1,
    Assistance = 2,
    WorldStone = 3,
    ThisWay = 4,
    LetsGo = 5,
    EPingSubRequestType_MAX = 6,
};

enum class EPlayerTravelResult {
    Unknown = 0,
    Success = 1,
    Ignored = 2,
    Ignored_NotServer = 3,
    Ignored_AlreadyTraveling = 4,
    Failure = 5,
    Failure_Timeout = 6,
    Failure_InvalidParameters = 7,
    Failure_NotEntitled = 8,
    Failure_ZoneNotFound = 9,
    Failure_ZoneNotLoaded = 10,
    Failure_ZoneLinkNotFound = 11,
    Failure_ZoneLinkNotLoaded = 12,
    Failure_ZoneLinkMissingComponent = 13,
    Failure_ZoneLinkMissingSpawnPoint = 14,
    EPlayerTravelResult_MAX = 15,
};

enum class EPlayerTravelState {
    Idle = 0,
    SynchronizingData = 1,
    PendingTravel = 2,
    Traveling = 3,
    PostTravel = 4,
    WaitingForServer = 5,
    WaitingForFinishTravel = 6,
    PendingCharSwap = 7,
    WaitingForClientToBeginTravel = 8,
    WaitingForClientToLoad = 9,
    FinalizingTravel = 10,
    WaitingForClient = 11,
    FindingSpawnLocation = 12,
    LoadingRootQuest = 13,
    LoadingDestinationZone = 14,
    MAX = 15,
};

enum class EPresenceJoinResult {
    Success = 0,
    IntroIncomplete = 1,
    NoCharacters = 2,
    ConnectFailed = 3,
    EPresenceJoinResult_MAX = 4,
};

enum class EPrismSegmentCategory {
    Red = 0,
    Blue = 1,
    Yellow = 2,
    RedRed = 3,
    BlueBlue = 4,
    YellowYellow = 5,
    RedBlue = 6,
    RedYellow = 7,
    BlueYellow = 8,
    None = 9,
    EPrismSegmentCategory_MAX = 10,
};

enum class EQuestMode {
    Campaign = 0,
    Adventure = 1,
    BossRush = 2,
    Survival = 3,
    None = 4,
    EQuestMode_MAX = 5,
};

enum class EQuestPrerequisiteStatus {
    NotRequired = 0,
    Required = 1,
    Ready = 2,
    Loaded = 3,
    Failed = 4,
    EQuestPrerequisiteStatus_MAX = 5,
};

enum class EQuestRecordsActiveState {
    CurrentlyActive = 0,
    MostRecentlyCached = 1,
    EQuestRecordsActiveState_MAX = 2,
};

enum class ERemnantCharacterType {
    Standard = 0,
    Hardcore = 1,
    Survival = 2,
    ERemnantCharacterType_MAX = 3,
};

enum class ERemnantDemoMode {
    None = 0,
    GamesComFloor = 1,
    GamesComPress = 2,
    ERemnantDemoMode_MAX = 3,
};

enum class ERemnantMaterialInputType {
    CappedPower = 0,
    WrappedPower = 1,
    NormalPower = 2,
    TotalPower = 3,
    Charges = 4,
    Constant = 5,
    ERemnantMaterialInputType_MAX = 6,
};

enum class ERemnantQuestDebugState {
    None = 0,
    Prototype = 1,
    WorkInProgress = 2,
    Final = 3,
    ERemnantQuestDebugState_MAX = 4,
};

enum class ERemnantQuestRarity {
    Common = 0,
    Uncommon = 1,
    Rare = 2,
    Epic = 3,
    Legendary = 4,
    ERemnantQuestRarity_MAX = 5,
};

enum class ERemnantQuestRewardType {
    Quest = 0,
    Objective = 1,
    Individual = 2,
    SharedPickup = 3,
    ERemnantQuestRewardType_MAX = 4,
};

enum class ERemnantQuestStatus {
    Unloaded = 0,
    Loading = 1,
    Creating = 2,
    Initializing = 3,
    NewComponentsLoading = 4,
    NewComponentsCreating = 5,
    Loaded = 6,
    Error = 7,
    ERemnantQuestStatus_MAX = 8,
};

enum class ERemnantQuestType {
    Default = 0,
    Root = 1,
    Static = 2,
    ERemnantQuestType_MAX = 3,
};

enum class ERemnantWeaponMaterialParameterType {
    Scalar = 0,
    Color = 1,
    ERemnantWeaponMaterialParameterType_MAX = 2,
};

enum class ESharedPickupType {
    NoSharedPickup = 0,
    SharePickup = 1,
    SharePickupAsCurrency = 2,
    SharePickupAsCurrencySplit = 3,
    ESharedPickupType_MAX = 4,
};

enum class ETacticalGraphNodeStatus {
    Generated = 0,
    Dirty = 1,
    Stitch = 2,
    ETacticalGraphNodeStatus_MAX = 3,
};

enum class ETailType {
    NoTail = 0,
    HalfTail = 1,
    FullTail = 2,
    ETailType_MAX = 3,
};

enum class ETargetSelectionType {
    Random = 0,
    HighestThreat = 1,
    LowestThreat = 2,
    ETargetSelectionType_MAX = 3,
};

enum class ETargetSwitchType {
    EventRegion = 0,
    KnownThreats = 1,
    ETargetSwitchType_MAX = 2,
};

enum class ETownLock {
    NoLock = 0,
    OnlyTown = 1,
    NotInTown = 2,
    ETownLock_MAX = 3,
};

enum class ETraitProgressionType {
    LegacyProgression = 0,
    CharacterProgression = 1,
    ETraitProgressionType_MAX = 2,
};

enum class ETraitSortProperty {
    None = 0,
    Level = 1,
    ETraitSortProperty_MAX = 2,
};

enum class ETraitSortType {
    Archetype = 0,
    Character = 1,
    Equipment = 2,
    ETraitSortType_MAX = 3,
};

enum class ETraitValidationType {
    NoValidation = 0,
    ValidateOnRemove = 1,
    ETraitValidationType_MAX = 2,
};

enum class EValidationType {
    Item = 0,
    Trait = 1,
    Progression = 2,
    EValidationType_MAX = 3,
};

enum class EWindupState {
    None = 0,
    Windup = 1,
    Overdraw = 2,
    EWindupState_MAX = 3,
};

enum class EWorldResetPlayerState {
    Idle = 0,
    FadeOutWorldDead = 1,
    FadeOutWorldRespawned = 2,
    FadeOutWorldAlive = 3,
    FadeInWorld = 4,
    WaitingForClient = 5,
    ReadyForReset = 6,
    EWorldResetPlayerState_MAX = 7,
};

enum class EWorldResetServerState {
    Idle = 0,
    Pending = 1,
    Respawning = 2,
    EWorldResetServerState_MAX = 3,
};

enum class EZoneLinkStatus {
    None = 0,
    Unloaded = 1,
    Loaded = 2,
    EZoneLinkStatus_MAX = 3,
};

enum class EZoneLinkType {
    Link = 0,
    Checkpoint = 1,
    Waypoint = 2,
    EZoneLinkType_MAX = 3,
};

enum class EZoneStatus {
    Unloaded = 0,
    Loading = 1,
    LoadingDynamicResources = 2,
    LoadingDynamicSubResources = 3,
    WaitingForServerLoading = 4,
    WaitingForServer = 5,
    Loaded = 6,
    Failed = 7,
    EZoneStatus_MAX = 8,
};

enum class EZoneTravelLock {
    None = 0,
    Menu = 1,
    Dialog = 2,
    Saving = 3,
    TravelMenu = 4,
    ConnectingPlayer = 5,
    Traveling = 6,
    Proximity = 7,
    Wounded = 8,
    QuestInit = 9,
    QuestMenu = 10,
    EZoneTravelLock_MAX = 11,
};

