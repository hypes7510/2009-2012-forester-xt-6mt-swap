enum class ButtonEvent {
    None = 0,
    Pressed = 1,
    Released = 2,
    ButtonEvent_MAX = 3,
};

enum class ButtonState {
    Pressed = 0,
    Released = 1,
    Down = 2,
    Up = 3,
    ButtonState_MAX = 4,
};

enum class CharacterFacing {
    MoveDir = 0,
    Camera = 1,
    Target = 2,
    TargetOnly = 3,
    TargetOnStart = 4,
    ImpactDirOnStart = 5,
    MoveDirOnStart = 6,
    TargetOrMoveDirOnStart = 7,
    TargetOrCameraOnStart = 8,
    RootRotation = 9,
    TargetOrNone = 10,
    Fixed = 11,
    MoveDirOnStartThenTarget = 12,
    NavLinkDirection = 13,
    Velocity = 14,
    MoveDirForwardsOnly = 15,
    DamageOwner = 16,
    DamageOwnerOnStart = 17,
    CameraOnStart = 18,
    Current = 19,
    CharacterFacing_MAX = 20,
};

enum class CompareOp {
    GreaterThan = 0,
    LessThan = 1,
    GreaterThanEqual = 2,
    LessThanEqual = 3,
    Equal = 4,
    CompareOp_MAX = 5,
};

enum class EAIDistanceType {
    XYZ = 0,
    XY = 1,
    Z = 2,
    EAIDistanceType_MAX = 3,
};

enum class EAITacticalPointType {
    Invalid = 0,
    LowCover = 1,
    CornerCoverLeft = 2,
    CornerCoverRight = 3,
    Dynamic = 4,
    Custom = 5,
    EAITacticalPointType_MAX = 6,
};

enum class EAchievementSyncMode {
    NoAchievementUnlock = 0,
    AchievementUnlock = 1,
    EAchievementSyncMode_MAX = 2,
};

enum class EActionType {
    Dialog = 0,
    Action = 1,
    Flow = 2,
    Trigger = 3,
    EActionType_MAX = 4,
};

enum class EActorContext {
    Actor = 0,
    Owner = 1,
    Target = 2,
    Weapon = 3,
    EActorContext_MAX = 4,
};

enum class EActorCustomizationMaterialParameterType {
    Scalar = 0,
    Color = 1,
    Texture = 2,
    Tween = 3,
    EActorCustomizationMaterialParameterType_MAX = 4,
};

enum class EActorModifierScope {
    StatsOnly = 0,
    Server = 1,
    ServerClient = 2,
    EActorModifierScope_MAX = 3,
};

enum class EAdhesionActivateMode {
    Always = 0,
    CameraInput = 1,
    CameraOrMoveInput = 2,
    EAdhesionActivateMode_MAX = 3,
};

enum EAdvButtonType {
    NormalButton = 0,
    Radio = 1,
    Push = 2,
    EAdvButtonType_MAX = 3,
};

enum class EAffiliation {
    SuperFriendly = 0,
    Friendly = 1,
    Neutral = 2,
    Hostile = 3,
    All = 4,
    EAffiliation_MAX = 5,
};

enum class EAmbientPriorityPolicy {
    FullyNested = 0,
    ManualLevelDepth = 1,
    EAmbientPriorityPolicy_MAX = 2,
};

enum class EAmbientSpawnState {
    Unloaded = 0,
    Loading = 1,
    Loaded = 2,
    Spawning = 3,
    Spawned = 4,
    EAmbientSpawnState_MAX = 5,
};

enum class EAnchorFaceOtherMethod {
    Instant = 0,
    InstantTeleportPhysics = 1,
    UseConvergeTime = 2,
    EAnchorFaceOtherMethod_MAX = 3,
};

enum class EAngleComponent {
    Yaw = 0,
    Pitch = 1,
    Roll = 2,
    EAngleComponent_MAX = 3,
};

enum class EAngleRef {
    Heading = 0,
    MoveDir = 1,
    InputDir = 2,
    ToTargetDir = 3,
    TacticalPointDir = 4,
    ToTacticalPoint = 5,
    CameraDir = 6,
    WorldUp = 7,
    Surface = 8,
    ToFollowTarget = 9,
    EAngleRef_MAX = 10,
};

enum class EAnimImpactTraceDirection {
    Down = 0,
    Forward = 1,
    EAnimImpactTraceDirection_MAX = 2,
};

enum class EAnimImpactType {
    Foot = 0,
    FootSprint = 1,
    FootScuff = 2,
    Hand = 3,
    HandSprint = 4,
    Land = 5,
    Body = 6,
    Slam = 7,
    EAnimImpactType_MAX = 8,
};

enum class EAnimationNamedSelectionMode {
    Random = 0,
    Directional = 1,
    DirectionalInput = 2,
    EAnimationNamedSelectionMode_MAX = 3,
};

enum class EAnimationState {
    Started = 0,
    Stopped = 1,
    EAnimationState_MAX = 2,
};

enum class EAnimationVelocityMode {
    Movement = 0,
    Simulated = 1,
    Override = 2,
    EAnimationVelocityMode_MAX = 3,
};

enum class EAssetCachePreloadMethod {
    OnGameInstanceInit = 0,
    OnPostLogin = 1,
    OnPostLoad = 2,
    Blueprint = 3,
    EAssetCachePreloadMethod_MAX = 4,
};

enum class EAttackType {
    AttackType_None = 0,
    AttackType_Melee = 1,
    AttackType_Ranged = 2,
    AttackType_MAX = 3,
};

enum class EAudioPlaybackTypes {
    None = 0,
    OneShot = 1,
    Looping = 2,
    EAudioPlaybackTypes_MAX = 3,
};

enum class EAutoArcType {
    None = 0,
    ArcHeight = 1,
    ArcSpeed = 2,
    EAutoArcType_MAX = 3,
};

enum class EAutoCenterCondition {
    Never = 0,
    NotMoving = 1,
    Moving = 2,
    MovingWithMoveInput = 3,
    Always = 4,
    EAutoCenterCondition_MAX = 5,
};

enum class EAutoFocusTraversal {
    None = 0,
    Auto = 1,
    EAutoFocusTraversal_MAX = 2,
};

enum class EAwarenessFlags {
    Undefined = 0,
    SmallCritter = 1,
    LargeCritter = 2,
    Monster = 3,
    Player = 4,
    UserType1 = 5,
    UserType2 = 6,
    UserType3 = 7,
    UserType4 = 8,
    EAwarenessFlags_MAX = 9,
};

enum class EAwarenessSignal {
    Sound = 0,
    Light = 1,
    EAwarenessSignal_MAX = 2,
};

enum class EAwarenessSource {
    Us = 0,
    Target = 1,
    EAwarenessSource_MAX = 2,
};

enum class EAwarenessState {
    None = 0,
    Alert = 1,
    Aware = 2,
    EAwarenessState_MAX = 3,
};

enum class EBaseLocationMethod {
    CapsuleBase = 0,
    MeshBase = 1,
    MeshCenter = 2,
    EBaseLocationMethod_MAX = 3,
};

enum class EBasePlatform {
    Unknown = 0,
    PC = 1,
    Xbox = 2,
    PlayStation = 3,
    EBasePlatform_MAX = 4,
};

enum class EBlackboardVariableType {
    Object = 0,
    Class = 1,
    Int = 2,
    Float = 3,
    Bool = 4,
    String = 5,
    Name = 6,
    EBlackboardVariableType_MAX = 7,
};

enum class EBoidMoveState {
    Idle = 0,
    Wander = 1,
    Goal = 2,
    Direction = 3,
    EBoidMoveState_MAX = 4,
};

enum class EBoidMoveType {
    Ground = 0,
    Water = 1,
    Air = 2,
    EBoidMoveType_MAX = 3,
};

enum class EBoidSpawnStyle {
    Ground = 0,
    Air = 1,
    EBoidSpawnStyle_MAX = 2,
};

enum class EBreakableState {
    Unbroken = 0,
    Breaking = 1,
    Broken = 2,
    EBreakableState_MAX = 3,
};

enum class EBuildType {
    Debug = 0,
    Development = 1,
    Test = 2,
    Shipping = 3,
    EBuildType_MAX = 4,
};

enum class ECameraFollow {
    Stationary = 0,
    FollowXYZ = 1,
    FollowZ = 2,
    ECameraFollow_MAX = 3,
};

enum class ECameraTurnDir {
    None = 0,
    Left = 1,
    Right = 2,
    ECameraTurnDir_MAX = 3,
};

enum class ECanClimbFilterMethod {
    AfterCurrentClimb = 0,
    ContinuousTransition = 1,
    Any = 2,
    ECanClimbFilterMethod_MAX = 3,
};

enum class EChallengeAchievementSyncMode {
    ServerDataAuthoratative = 0,
    ClientDataAuthoratative = 1,
    NeitherIsAuthoritative = 2,
    EChallengeAchievementSyncMode_MAX = 3,
};

enum class EChallengeAuthorityType {
    Any = 0,
    Server = 1,
    Local = 2,
    EChallengeAuthorityType_MAX = 3,
};

enum class EChallengeBroadcastType {
    Everyone = 0,
    Local = 1,
    Specified = 2,
    EChallengeBroadcastType_MAX = 3,
};

enum class EChallengeObjectType {
    Increment = 0,
    Threshold = 1,
    EChallengeObjectType_MAX = 2,
};

enum class EChallengeScope {
    LocalOnly = 0,
    HostOnly = 1,
    Everyone = 2,
    EChallengeScope_MAX = 3,
};

enum class EChallengeTrigger {
    Unlocked = 0,
    Revealed = 1,
    Updated = 2,
    Complete = 3,
    RankComplete = 4,
    EChallengeTrigger_MAX = 5,
};

enum class EChargeState {
    None = 0,
    Charging = 1,
    Success = 2,
    Fail = 3,
    EChargeState_MAX = 4,
};

enum class EChargeableActivateType {
    Press = 0,
    Hold = 1,
    EChargeableActivateType_MAX = 2,
};

enum class ECheatExecutionType {
    CHEAT_CONSOLE = 0,
    CHEAT_MANAGER = 1,
    CHEAT_BLUEPRINT = 2,
    CHEAT_MAX = 3,
};

enum class ECincematicMode {
    None = 0,
    Complete = 1,
    ECincematicMode_MAX = 2,
};

enum class EClampVelocityBrakeType {
    Full = 0,
    Horizontal = 1,
    Vertical = 2,
    EClampVelocityBrakeType_MAX = 3,
};

enum class EClampVelocityHorizontalDirection {
    Current = 0,
    Input = 1,
    Facing = 2,
    EClampVelocityHorizontalDirection_MAX = 3,
};

enum class ECliffWallCheckMethod {
    Front = 0,
    LeftRight = 1,
    ECliffWallCheckMethod_MAX = 2,
};

enum class EClimbAnimationType {
    Generic = 0,
    Start = 1,
    Stop = 2,
    Loop = 3,
    EClimbAnimationType_MAX = 4,
};

enum class EClimbDirectionBias {
    Right = 0,
    Left = 1,
    DontCare = 2,
    EClimbDirectionBias_MAX = 3,
};

enum class EClimbFacing {
    Surface = 0,
    Spline = 1,
    Hanging = 2,
    Overhead = 3,
    EClimbFacing_MAX = 4,
};

enum class EClimbInputMethod {
    None = 0,
    MoveInput = 1,
    Prompt = 2,
    MoveInputAndPrompt = 3,
    EClimbInputMethod_MAX = 4,
};

enum class EClimbMoveInputFilter {
    Any = 0,
    HorizontalOnly = 1,
    VerticalOnly = 2,
    EClimbMoveInputFilter_MAX = 3,
};

enum class EClimbMovementType {
    Discrete = 0,
    Continuous = 1,
    EClimbMovementType_MAX = 2,
};

enum class EClimbStateType {
    Traversal = 0,
    Reorient = 1,
    Idle = 2,
    EClimbStateType_MAX = 3,
};

enum class EClimbTransitionResult {
    Success = 0,
    Failure = 1,
    SuccessWithInput = 2,
    Occupied = 3,
    EClimbTransitionResult_MAX = 4,
};

enum class EClimbTransitionType {
    Any = 0,
    Contiguous = 1,
    NonContiguous = 2,
    NonContiguousWithInputPrompt = 3,
    EClimbTransitionType_MAX = 4,
};

enum class EClimbTurnAwayDirection {
    Left = 0,
    Right = 1,
    None = 2,
    EClimbTurnAwayDirection_MAX = 3,
};

enum class EClimbValidationMode {
    RootMotion = 0,
    ActorOrientation = 1,
    EClimbValidationMode_MAX = 2,
};

enum class EClimbingQueryStatus {
    Successful = 0,
    PendingTraversal = 1,
    PendingInput = 2,
    PendingOccupancy = 3,
    Failure = 4,
    EClimbingQueryStatus_MAX = 5,
};

enum class EClimbingSurfaceModifierType {
    NoSurfaces = 0,
    AllowSurfaces = 1,
    EClimbingSurfaceModifierType_MAX = 2,
};

enum class EClimbingTransitionRequiredInput {
    Any = 0,
    None = 1,
    MoveInputOnly = 2,
    PromptOnly = 3,
    MoveInputAndPrompt = 4,
    RequiresMoveInput = 5,
    RequiresPrompt = 6,
    EClimbingTransitionRequiredInput_MAX = 7,
};

enum class ECombatSize {
    Normal = 0,
    Big = 1,
    ECombatSize_MAX = 2,
};

enum class EConvergeToType {
    TacticalPoint = 0,
    BlackboardKey = 1,
    LocalPlayer = 2,
    EConvergeToType_MAX = 3,
};

enum class ECooldownAction {
    SetCooldown = 0,
    ResetCooldown = 1,
    ResetCooldownOnExit = 2,
    ECooldownAction_MAX = 3,
};

enum class ECooldownScope {
    Local = 0,
    Target = 1,
    ECooldownScope_MAX = 2,
};

enum class ECooldownType {
    Named = 0,
    AllNames = 1,
    Global = 2,
    ECooldownType_MAX = 3,
};

enum class ECullCategory {
    NONE = 0,
    TRACERS = 1,
    SOUNDS_ATTACHED = 2,
    DECAL = 4,
    PROJECTILES = 8,
    ECullCategory_MAX = 9,
};

enum class ECursorInteractBehavior {
    Press = 0,
    Release = 1,
    UpAndDown = 2,
    ECursorInteractBehavior_MAX = 3,
};

enum class ECursorInteractType {
    Focus = 0,
    Release = 1,
    ECursorInteractType_MAX = 2,
};

enum class ECursorOverType {
    Enter = 0,
    Exit = 1,
    ECursorOverType_MAX = 2,
};

enum class ECustomCollisionEnabled {
    Enabled = 0,
    Disabled = 1,
    ECustomCollisionEnabled_MAX = 2,
};

enum class ECustomMovementMode {
    Swinging = 0,
    Floating = 1,
    ECustomMovementMode_MAX = 2,
};

enum class EDamageAuthority {
    Client = 0,
    Server = 1,
    EDamageAuthority_MAX = 2,
};

enum class EDamageNumbersVisibility {
    Hidden = 0,
    Shown = 1,
    IgnoresPower = 2,
    EDamageNumbersVisibility_MAX = 3,
};

enum class EDeadReason {
    Damage = 0,
    Fall = 1,
    GameSpecific1 = 2,
    EDeadReason_MAX = 3,
};

enum class EDebrisCullingMethod {
    CullByTime = 0,
    CullByDistance = 1,
    EDebrisCullingMethod_MAX = 2,
};

enum class EDebugPrintContext {
    ACTOR = 0,
    SCREEN = 1,
    EDebugPrintContext_MAX = 2,
};

enum class EDecalReceiverType {
    Inherit = 0,
    Enabled = 1,
    Disabled = 2,
    EDecalReceiverType_MAX = 3,
};

enum class EDetailLevel {
    Low = 0,
    Medium = 1,
    High = 2,
    EDetailLevel_MAX = 3,
};

enum class EDetailPriority {
    Low = 0,
    Normal = 1,
    High = 2,
    Manditory = 3,
    EDetailPriority_MAX = 4,
};

enum class EDialogBeginMethod {
    AddDuplicates = 0,
    AddIfNotOnTop = 1,
    AddIfNotOnStack = 2,
    EDialogBeginMethod_MAX = 3,
};

enum class EDialogLocation {
    None = 0,
    Center = 1,
    CameraCenter = 2,
    HMDAnchor = 3,
    EDialogLocation_MAX = 4,
};

enum class EDialogSpeakerGender {
    Male = 0,
    Female = 1,
    EDialogSpeakerGender_MAX = 2,
};

enum class EDialogType {
    Default = 0,
    DialogInterrupt = 1,
    DialogOption = 2,
    EDialogType_MAX = 3,
};

enum class EDirectionSide {
    Left = 0,
    Right = 1,
    Middle = 2,
    Custom = 3,
    DontCare = 4,
    EDirectionSide_MAX = 5,
};

enum class EDirectionalAnimationComponent {
    YawOnly = 0,
    PitchOnly = 1,
    PitchAndYaw = 2,
    EDirectionalAnimationComponent_MAX = 3,
};

enum class EDirectionalAnimationFilter {
    None = 0,
    DefaultToLeft = 1,
    DefaultToRight = 2,
    EDirectionalAnimationFilter_MAX = 3,
};

enum class EDisabledWeaponVisuals {
    ShowDefaultReticule = 0,
    ShowDefaultReticuleWithDisabledColor = 1,
    ShowReticule = 2,
    ShowReticuleWithDisabledColor = 3,
    NoReticule = 4,
    EDisabledWeaponVisuals_MAX = 5,
};

enum class EDropState {
    Idle = 0,
    Dropping = 1,
    Bounce = 2,
    SecondBounce = 3,
    EDropState_MAX = 4,
};

enum class EEaseType {
    EaseIn = 0,
    EaseOut = 1,
    EaseInOut = 2,
    NoEase = 3,
    EEaseType_MAX = 4,
};

enum class EEffectSpawnDirection {
    ImpactNormal = 0,
    PhantomDirection = 1,
    NegativePhantomDirection = 2,
    RandomDirection = 3,
    SpecificDirection = 4,
    EEffectSpawnDirection_MAX = 5,
};

enum class EEncounterFlags {
    ShuffleSpawns = 0,
    EEncounterFlags_MAX = 1,
};

enum class EEntitlementPlatform {
    Default = 0,
    Steam = 1,
    Epic = 2,
    XboxSeries = 3,
    PS5 = 4,
    WinGDK = 5,
    EEntitlementPlatform_MAX = 6,
};

enum class EEnvQueryCancelBehavior {
    Pause = 0,
    Reset = 1,
    EEnvQueryCancelBehavior_MAX = 2,
};

enum class EEnvQueryDecoratorAction {
    PathToTacticalPoint = 0,
    TacticalPointOnly = 1,
    None = 2,
    EEnvQueryDecoratorAction_MAX = 3,
};

enum class EEquipAttachType {
    Active = 0,
    Inactive = 1,
    Stowed = 2,
    EEquipAttachType_MAX = 3,
};

enum class EEquipmentTarget {
    BothWeapons = 0,
    ActiveWeapon = 1,
    TargetSlot = 2,
    EEquipmentTarget_MAX = 3,
};

enum class EEquipmentTrackHandSetting {
    NoChange = 0,
    SetInHand = 1,
    SetNotInHand = 2,
    EEquipmentTrackHandSetting_MAX = 3,
};

enum class EEquipmentTrackStatusSetting {
    NoChange = 0,
    Equip = 1,
    Unequip = 2,
    EEquipmentTrackStatusSetting_MAX = 3,
};

enum class EEventTreeCompletionMode {
    KeepState = 0,
    RestoreStateOnCompletion = 1,
    RestoreStateStomped = 2,
    IgnoreOnStomped = 3,
    EEventTreeCompletionMode_MAX = 4,
};

enum class EExperienceReason {
    Default = 0,
    Kill = 1,
    Reward = 2,
    EExperienceReason_MAX = 3,
};

enum class EFadeDirection {
    FD_In = 0,
    FD_Out = 1,
    FD_MAX = 2,
};

enum class EFallConditionCheck {
    IsNotFalling = 0,
    IsSafeFall = 1,
    IsUnsafeFall = 2,
    IsFatalFall = 3,
    IsUnsafeOrFatalFall = 4,
    IsFalling = 5,
    EFallConditionCheck_MAX = 6,
};

enum class EFireOutExec {
    Hit = 0,
    Destroyed = 1,
    EFireOutExec_MAX = 2,
};

enum class EGroundCheckType {
    OnGround = 0,
    NearGround = 1,
    EGroundCheckType_MAX = 2,
};

enum class EHandedness {
    Right = 0,
    Left = 1,
    EHandedness_MAX = 2,
};

enum class EHardwareCursorStyle {
    None = 0,
    Default = 1,
    Hovered = 2,
    EHardwareCursorStyle_MAX = 3,
};

enum class EHeuristicBoundsPanelAlignment {
    TopLeft = 0,
    Top = 1,
    TopRight = 2,
    Right = 3,
    BottomRight = 4,
    Bottom = 5,
    BottomLeft = 6,
    Left = 7,
    Center = 8,
    EHeuristicBoundsPanelAlignment_MAX = 9,
};

enum class EHeuristicBoundsShape {
    Disc = 0,
    Box = 1,
    EHeuristicBoundsShape_MAX = 2,
};

enum class EHeuristicBoundsTraceResult {
    Fail_OutOfRange = 0,
    Fail_OutsideFoV = 1,
    Fail_OutsideBounds = 2,
    Success = 3,
    EHeuristicBoundsTraceResult_MAX = 4,
};

enum class EHitPauseMode {
    AnyDamage = 0,
    DamagedCharactersOnly = 1,
    EHitPauseMode_MAX = 2,
};

enum class EHitResult {
    Hit = 0,
    Evade = 1,
    Block = 2,
    EHitResult_MAX = 3,
};

enum class EHitValidationType {
    Standard = 0,
    Piercing = 1,
    EHitValidationType_MAX = 2,
};

enum class EHitscanPierce {
    None = 0,
    Damageable = 1,
    Character = 2,
    EHitscanPierce_MAX = 3,
};

enum class EHudInteractiveType {
    None = 0,
    InteractiveState = 1,
    InteractiveMashState = 2,
    Item = 3,
    Revive = 4,
    Climb = 5,
    EHudInteractiveType_MAX = 6,
};

enum class EInitialFacing {
    MoveDir = 0,
    Camera = 1,
    Velocity = 2,
    Target = 3,
    TargetOnly = 4,
    Surface = 5,
    EInitialFacing_MAX = 6,
};

enum class EInputConflictGroup {
    Gameplay = 0,
    UI = 1,
    EInputConflictGroup_MAX = 2,
};

enum class EInputDevice {
    None = 0,
    KeyboardAndMouse = 1,
    Gamepad = 2,
    Touch = 3,
    EInputDevice_MAX = 4,
};

enum class EInspectStatType {
    Standard = 0,
    Modifier = 1,
    PerSecond = 2,
    Scalar = 3,
    Seconds = 4,
    Requirement = 5,
    Affinity = 6,
    Custom = 7,
    Bar = 8,
    EInspectStatType_MAX = 9,
};

enum class EInspectableConditionCheck {
    IsOccupied = 0,
    IsInTransition = 1,
    IsInteractingActorLocal = 2,
    EInspectableConditionCheck_MAX = 3,
};

enum class EIntensityState {
    BuildUp = 0,
    Peak = 1,
    Relax = 2,
    EIntensityState_MAX = 3,
};

enum class EInteractArcValidationType {
    Ignore = 0,
    AngleOnly = 1,
    AngleAndPosition = 2,
    FacingOnly = 3,
    PositionOnly = 4,
    FacingAndPosition = 5,
    EInteractArcValidationType_MAX = 6,
};

enum class EInteractiveConvergeMode {
    NoConverge = 0,
    AttachOnly = 1,
    FaceAnchor = 2,
    Converge = 3,
    ConvergeKeepUpright = 4,
    EInteractiveConvergeMode_MAX = 5,
};

enum class EInteractiveHost {
    Us = 0,
    Other = 1,
    EInteractiveHost_MAX = 2,
};

enum class EInteractiveInitiator {
    Us = 0,
    Other = 1,
    EInteractiveInitiator_MAX = 2,
};

enum class EInteractivePushForceLocation {
    None = 0,
    Anchor = 1,
    AnchorAlignedToInput = 2,
    NonAnchor = 3,
    EInteractivePushForceLocation_MAX = 4,
};

enum class EInteractiveResult {
    NoResult = 0,
    Success = 1,
    Failure = 2,
    EInteractiveResult_MAX = 3,
};

enum class EInteractiveType {
    Info = 0,
    Action = 1,
    Event = 2,
    EInteractiveType_MAX = 3,
};

enum class EInventoryAccess {
    Private = 0,
    Public = 1,
    EInventoryAccess_MAX = 2,
};

enum class EInvincibleHandlingMethod {
    DamageFails = 0,
    ZeroDamage = 1,
    LockHealth = 2,
    EInvincibleHandlingMethod_MAX = 3,
};

enum class EItemGenTableType {
    Standard = 0,
    IndividualChance = 1,
    EItemGenTableType_MAX = 2,
};

enum class EItemNotifyReason {
    Default = 0,
    PickedUp = 1,
    Crafted = 2,
    Reward = 3,
    AccountKeeping = 4,
    Transfer = 5,
    Custom1 = 6,
    Custom2 = 7,
    Custom3 = 8,
    Custom4 = 9,
    EItemNotifyReason_MAX = 10,
};

enum class EItemQuerySortMethod {
    Unsorted = 0,
    Sort = 1,
    SortPrioritizeEquipped = 2,
    SortPrioritizeHtLPrice = 3,
    SortPrioritizeLtHPrice = 4,
    NewFirst = 5,
    Favorited = 6,
    EItemQuerySortMethod_MAX = 7,
};

enum class EItemUseType {
    SinglePress = 0,
    DoublePress = 1,
    Hold = 2,
    Release = 3,
    EItemUseType_MAX = 4,
};

enum class EJumpStateType {
    Approach = 0,
    Impulse = 1,
    EJumpStateType_MAX = 2,
};

enum class EJumpType {
    NavLink = 0,
    ToTarget = 1,
    ToTargetKeepFacing = 2,
    EJumpType_MAX = 3,
};

enum class ELODVolumeFilterClass {
    StaticMesh = 0,
    Decal = 1,
    Blueprints = 2,
    ELODVolumeFilterClass_MAX = 3,
};

enum class ELODVolumeFilterType {
    SubString = 0,
    Class = 1,
    Reference = 2,
    ELODVolumeFilterType_MAX = 3,
};

enum class ELODVolumeRangeType {
    Invalid = 0,
    NearRange = 1,
    MidRange = 2,
    OutOfRange = 3,
    ELODVolumeRangeType_MAX = 4,
};

enum class ELODVolumeVisibility {
    All = 0,
    None = 1,
    Near = 2,
    Distant = 3,
    ELODVolumeVisibility_MAX = 4,
};

enum class ELadderCacheType {
    NotCached = 0,
    TransitionCache = 1,
    DescriptorCache = 2,
    ELadderCacheType_MAX = 3,
};

enum class ELadderClimbDirection {
    UP = 0,
    DOWN = 1,
    ELadderClimbDirection_MAX = 2,
};

enum class ELadderDistanceAnimTag {
    None = 0,
    RungsFromTop = 1,
    RungsFromBottom = 2,
    ELadderDistanceAnimTag_MAX = 3,
};

enum class ELadderEntryType {
    BestApproch = 0,
    BottomOnly = 1,
    TopOnly = 2,
    ELadderEntryType_MAX = 3,
};

enum class ELadderOccupancySearch {
    RUNG_ABOVE = 0,
    RUNG_BELOW = 1,
    ENTRY_FROM_TOP = 2,
    ENTRY_FROM_BOTTOM = 3,
    ELadderOccupancySearch_MAX = 4,
};

enum class ELadderPathSearch {
    TARGET_ABOVE = 0,
    TARGET_BELOW = 1,
    ANY_PATH = 2,
    ELadderPathSearch_MAX = 3,
};

enum class ELadderPathToValidate {
    CurrentPath = 0,
    NewPath = 1,
    BestPath = 2,
    ELadderPathToValidate_MAX = 3,
};

enum class ELadderQueryType {
    Raycast = 0,
    Radial = 1,
    Bounds = 2,
    ELadderQueryType_MAX = 3,
};

enum class ELadderTrafficType {
    Occupancy = 0,
    Interest = 1,
    All = 2,
    ELadderTrafficType_MAX = 3,
};

enum class ELastAttackCondition {
    AttackHitCharacter = 0,
    AttackHitEnvironment = 1,
    AttackWasBlocked = 2,
    AttackWasBlockCountered = 3,
    AttackWasEvaded = 4,
    ELastAttackCondition_MAX = 5,
};

enum class ELedgeGrabType {
    Solid = 0,
    Inset = 1,
    Hanging = 2,
    Cling = 3,
    ELedgeGrabType_MAX = 4,
};

enum class ELevelContextFallback {
    Instigator = 0,
    Root = 1,
    WorldContext = 2,
    Owner = 3,
    ELevelContextFallback_MAX = 4,
};

enum class ELineFittingMethod {
    AverageDirection = 0,
    LeastSquares = 1,
    OrthogonalRegression = 2,
    ELineFittingMethod_MAX = 3,
};

enum class ELocalizationLanguage {
    en = 0,
    es = 1,
    de = 2,
    fr = 3,
    ja = 4,
    ko = 5,
    zh = 6,
    ar = 7,
    fa = 8,
    it = 9,
    pl = 10,
    ru = 11,
    pt = 12,
    ELocalizationLanguage_MAX = 13,
};

enum class ELogicalOperator {
    And = 0,
    Or = 1,
    Xor = 2,
    ELogicalOperator_MAX = 3,
};

enum class ELookTargetType {
    Simple = 0,
    OnlyIfTargeted = 1,
    OnlyWithLOS = 2,
    ELookTargetType_MAX = 3,
};

enum class EMVPCompareRule {
    Higher = 0,
    Lower = 1,
    LowerAllowZero = 2,
    EMVPCompareRule_MAX = 3,
};

enum class EMapGenAttributeScope {
    Tile = 0,
    Region = 1,
    World = 2,
    EMapGenAttributeScope_MAX = 3,
};

enum class EMapGenState {
    Uninitialized = 0,
    WaitForServer = 1,
    LoadingTemplate = 2,
    LoadingTemplateSubLevels = 3,
    Loading = 4,
    LoadingSubLevels = 5,
    ProcessingInitialTiles = 6,
    Initialized = 7,
    Failed = 8,
    EMapGenState_MAX = 9,
};

enum class EMoveInputMethod {
    CameraRelativeYaw = 0,
    CameraRelativeYawAndPitch = 1,
    EMoveInputMethod_MAX = 2,
};

enum class EMoveInputType {
    Full = 0,
    Horizontal = 1,
    Vertical = 2,
    Upwards = 3,
    Downwards = 4,
    EMoveInputType_MAX = 5,
};

enum class EMsgCategory {
    Loading = 0,
    PreRuntime = 1,
    Runtime = 2,
    FBXImport = 3,
    EMsgCategory_MAX = 4,
};

enum class EMsgSeverity {
    Error = 0,
    Warning = 1,
    Info = 2,
    EMsgSeverity_MAX = 3,
};

enum class EMusicEvent {
    None = 0,
    BeginLevelLoad = 1,
    FinishLevelLoad = 2,
    EMusicEvent_MAX = 3,
};

enum class EMusicIntensity {
    Ambient = 0,
    Tension = 1,
    CombatLow = 2,
    CombatMid = 3,
    CombatHigh = 4,
    EMusicIntensity_MAX = 5,
};

enum class EMusicState {
    None = 0,
    Conversation = 1,
    Ambient = 2,
    Tension = 3,
    Combat = 4,
    EMusicState_MAX = 5,
};

enum class ENavAreaFlag {
    Default = 0,
    Jump = 1,
    Fall = 2,
    Ladder = 3,
    LadderOff = 4,
    Vault = 5,
    VaultOn = 6,
    VaultOnMid = 7,
    VaultOnHigh = 8,
    VaultOverMid = 9,
    VaultOverHigh = 10,
    Custom1 = 11,
    Custom2 = 12,
    Custom3 = 13,
    Custom4 = 14,
    MAX = 15,
};

enum class ENavModifierGunfireShape {
    Box = 0,
    Cylinder = 1,
    ENavModifierGunfireShape_MAX = 2,
};

enum class ENavigationType {
    Unknown = 0,
    Ground = 1,
    Air = 2,
    Water = 3,
    ENavigationType_MAX = 4,
};

enum class ENodePathStatus {
    Idle = 0,
    Pathing = 1,
    Waiting = 2,
    Complete = 3,
    DontCare = 4,
    ENodePathStatus_MAX = 5,
};

enum class ENotificationType {
    NewTrait = 0,
    UpgradedTrait = 1,
    Level = 2,
    Generic = 3,
    Item = 4,
    ItemUpgrade = 5,
    NewArchetype = 6,
    UpgradedArchetype = 7,
    AccountAward = 8,
    ENotificationType_MAX = 9,
};

enum class ENotifyOptimizationType {
    None = 0,
    Queued = 1,
    ENotifyOptimizationType_MAX = 2,
};

enum class EObjectiveType {
    Standard = 0,
    Link = 1,
    EObjectiveType_MAX = 2,
};

enum class EOrientTowardsHeadingCondition {
    Never = 0,
    MoveInput = 1,
    Moving = 2,
    MovingAndMoveInput = 3,
    MovingOrMoveInput = 4,
    Always = 5,
    EOrientTowardsHeadingCondition_MAX = 6,
};

enum class EParamApply {
    ApplyOnAdd = 0,
    ApplyOnRemove = 1,
    ApplyOnAddAndReverseOnRemove = 2,
    EParamApply_MAX = 3,
};

enum class EPathState {
    DontCare = 0,
    NotValid = 1,
    Valid = 2,
    EPathState_MAX = 3,
};

enum class EPerfComponentType {
    Baseline = 0,
    Decal = 1,
    Skeletal = 2,
    Spline = 3,
    Mesh = 4,
    Nanite = 5,
    Foliage = 6,
    Lighting = 7,
    VFX = 8,
    None = 9,
    EPerfComponentType_MAX = 10,
};

enum class EPerfSceneState {
    None = 0,
    Movable = 1,
    Rendered = 2,
    NonRendered = 3,
    Done = 4,
    EPerfSceneState_MAX = 5,
};

enum class EPerfTimeType {
    Frame = 0,
    Game = 1,
    Render = 2,
    RHI = 3,
    GPU = 4,
    Draws = 5,
    Prims = 6,
    None = 7,
    EPerfTimeType_MAX = 8,
};

enum class EPhysicsBoundsForceDirection {
    X = 0,
    Y = 1,
    Z = 2,
    EPhysicsBoundsForceDirection_MAX = 3,
};

enum class EPhysicsBoundsForceType {
    Push = 0,
    Pull = 1,
    EPhysicsBoundsForceType_MAX = 2,
};

enum class EPlatform {
    Unknown = 0,
    PC = 1,
    WinGDK = 2,
    SteamDeck = 3,
    PS5 = 4,
    XboxSeriesS = 5,
    XboxSeriesX = 6,
    EPlatform_MAX = 7,
};

enum class EPlayerJoinState {
    Disconnected = 0,
    SynchronizingData = 1,
    JoiningAsPlayer = 2,
    JoiningAsSpectator = 3,
    JoinedAsPlayer = 4,
    JoinedAsSpectator = 5,
    EPlayerJoinState_MAX = 6,
};

enum class EPlayerPossessionGenderTarget {
    Male = 0,
    Female = 1,
    EPlayerPossessionGenderTarget_MAX = 2,
};

enum class EPlayerPossessionType {
    NoPlayerPossession = 0,
    Local = 1,
    Instigator = 2,
    Player1 = 3,
    Player2 = 4,
    Player3 = 5,
    Player4 = 6,
    EPlayerPossessionType_MAX = 7,
};

enum class EPlayerRelevancyMode {
    None = 0,
    ForceEvaluate = 1,
    AlwaysRelevantIfInAggroGroup = 2,
    AlwaysRelevant = 3,
    EPlayerRelevancyMode_MAX = 4,
};

enum class EPortalRenderState {
    Disabled = 0,
    Enabled = 1,
    EnabledNotRendered = 2,
    EnabledNoRecursion = 3,
    EPortalRenderState_MAX = 4,
};

enum class EPositionSource {
    Target = 0,
    Property = 1,
    Blackboard = 2,
    EPositionSource_MAX = 3,
};

enum class EProjectileBounceMode {
    DoFullSimulation = 0,
    StopAfterValidHit = 1,
    StopAfterHitTarget = 2,
    EProjectileBounceMode_MAX = 3,
};

enum class EProjectileSimMode {
    HitsOnly = 0,
    HitsAndOverlaps = 1,
    HitsAndOverlapsForcePawn = 2,
    EProjectileSimMode_MAX = 3,
};

enum class EPushIKMethod {
    SnapToPoint = 0,
    TraceForSurface = 1,
    EPushIKMethod_MAX = 2,
};

enum class EPushMethod {
    Impulse = 0,
    Torque = 1,
    EPushMethod_MAX = 2,
};

enum class EPushState {
    Idle = 0,
    Starting = 1,
    Pushing = 2,
    Stopping = 3,
    EPushState_MAX = 4,
};

enum class EQuantityValidationType {
    ValidateAnyChange = 0,
    ValidateIncrease = 1,
    ValidateDecrease = 2,
    NoValidation = 3,
    EQuantityValidationType_MAX = 4,
};

enum class EQueryShapeType {
    Sphere = 0,
    Box = 1,
    EQueryShapeType_MAX = 2,
};

enum class EQuestComponentStatus {
    Unloaded = 0,
    Loading = 1,
    ChildrenLoading = 2,
    Loaded = 3,
    EQuestComponentStatus_MAX = 4,
};

enum class EQuestCreationStatus {
    AwatingCreation = 0,
    CreatingChildren = 1,
    Finished = 2,
    EQuestCreationStatus_MAX = 3,
};

enum class EQuestEntityOwnerContext {
    Quest = 0,
    Actor = 1,
    NoOverride = 2,
    EQuestEntityOwnerContext_MAX = 3,
};

enum class EQuestEventTreeType {
    Default = 0,
    Interrupt = 1,
    DialogOption = 2,
    EQuestEventTreeType_MAX = 3,
};

enum class EQuestResult {
    Success = 0,
    Failure = 1,
    EQuestResult_MAX = 2,
};

enum class EQuestState {
    None = 0,
    Active = 1,
    Complete = 2,
    EQuestState_MAX = 3,
};

enum class EQuestSwitchResult {
    QuestNotStarted = 0,
    QuestInProgress = 1,
    QuestCompleteSuccess = 2,
    QuestCompleteFailure = 3,
    All = 4,
    EQuestSwitchResult_MAX = 5,
};

enum class ERangedWeaponTrajectoryMode {
    Socket = 0,
    SocketToAimTarget = 1,
    SocketToAimTargetIgnoreCharacters = 2,
    Camera = 3,
    ERangedWeaponTrajectoryMode_MAX = 4,
};

enum class ERecipeType {
    Craft = 0,
    Decompose = 1,
    Upgrade = 2,
    Infusion = 3,
    ERecipeType_MAX = 4,
};

enum class ERecordType {
    Increment = 0,
    Decrement = 1,
    HighPass = 2,
    LowPass = 3,
    ERecordType_MAX = 4,
};

enum class EReloadInteractiveMode {
    Actors = 0,
    MashableActors = 1,
    Items = 2,
    Revive = 3,
    EReloadInteractiveMode_MAX = 4,
};

enum class EReplicatedMovementRotationReplication {
    Walking = 0,
    Flying = 1,
    EReplicatedMovementRotationReplication_MAX = 2,
};

enum class EResourceDistribution {
    Quantity = 0,
    Per10Tiles = 1,
    Per100SpawnPoints = 2,
    EResourceDistribution_MAX = 3,
};

enum class EResurrectTargetType {
    Dead = 0,
    Wounded = 1,
    Both = 2,
    EResurrectTargetType_MAX = 3,
};

enum class EReticuleAlignment {
    Outside = 0,
    Centered = 1,
    EReticuleAlignment_MAX = 2,
};

enum class EReticuleDrawMode {
    RangedWeaponRequired = 0,
    AimCameraRequired = 1,
    AimCameraAndRangedWeaponRequired = 2,
    Always = 3,
    EReticuleDrawMode_MAX = 4,
};

enum class EReticuleGetterType {
    Float = 0,
    Int = 1,
    Bool = 2,
    EReticuleGetterType_MAX = 3,
};

enum class EReticuleMaterialDrawMode {
    FillRadius = 0,
    FixedSize = 1,
    InnerRadius = 2,
    EReticuleMaterialDrawMode_MAX = 3,
};

enum class EReticulePieceDisableMode {
    Always = 0,
    WithConditions = 1,
    Never = 2,
    OnlyWhileDisabled = 3,
    EReticulePieceDisableMode_MAX = 4,
};

enum class ERevokeType {
    Default = 0,
    Remove = 1,
    Disable = 2,
    ERevokeType_MAX = 3,
};

enum class ERootMotionVelocityMethod {
    RootMotionOnly = 0,
    IgnoreRootMotion = 1,
    AccumulativeRootMotion = 2,
    ApplyAsDelta = 3,
    IgnoreGravity = 4,
    ApplyGravityWithDownwardRootMotion = 5,
    ERootMotionVelocityMethod_MAX = 6,
};

enum class EScalabilityGroup {
    ShadowQuality = 0,
    PostProcessing = 1,
    FoliageQuality = 2,
    EffectsQuality = 3,
    ViewDistanceQuality = 4,
    EScalabilityGroup_MAX = 5,
};

enum class ESequenceOriginLocationOverride {
    DialogOwner = 0,
    DialogInstigator = 1,
    LocalPlayer = 2,
    DialogVariableObject = 3,
    NoOverride = 4,
    ESequenceOriginLocationOverride_MAX = 5,
};

enum class ESettingsPlatforms {
    PC = 1,
    XboxSeriesX = 2,
    XboxSeriesS = 4,
    PS5 = 8,
    SteamDeck = 16,
    ESettingsPlatforms_MAX = 17,
};

enum class ESilhouetteType {
    Default = 0,
    Wounded = 1,
    ESilhouetteType_MAX = 2,
};

enum class ESilhouetteVisibility {
    WhenNotVisible = 0,
    WhenVisible = 1,
    Always = 2,
    ESilhouetteVisibility_MAX = 3,
};

enum class ESoftCollisionMode {
    Enabled = 0,
    Disabled = 1,
    Bully = 2,
    Coward = 3,
    ESoftCollisionMode_MAX = 4,
};

enum class ESpawnDelayType {
    DelayedSpawn = 0,
    DelayedTriggers = 1,
    DelayedSpawnAndTriggers = 2,
    Disabled = 3,
    ESpawnDelayType_MAX = 4,
};

enum class ESpawnFlags {
    None = 0,
    NavMesh = 1,
    NavAccessible = 2,
    OutOfSight = 4,
    InView = 8,
    InFieldOfView = 16,
    ESpawnFlags_MAX = 17,
};

enum class ESpawnFrom {
    Random = 0,
    Cardinal = 1,
    Front = 2,
    Behind = 3,
    FrontThenRandom = 4,
    ESpawnFrom_MAX = 5,
};

enum class ESpawnPointType {
    Player = 0,
    Enemy = 1,
    ESpawnPointType_MAX = 2,
};

enum class ESpawnTableType {
    List = 0,
    Table = 1,
    TableGroup = 2,
    IndividualChance = 3,
    IndividualChanceOneShot = 4,
    IndividualChanceSpawnOnce = 5,
    ESpawnTableType_MAX = 6,
};

enum class ESpawnThrottling {
    NoThrottling = 0,
    ThrottleWeightOnPlayers = 1,
    ThrottleWeightFromAllSpawns = 2,
    ThrottleWeightFromEncounter = 3,
    ThrottleWeightFromOwnerEncounters = 4,
    ESpawnThrottling_MAX = 5,
};

enum class ESpawnType {
    All = 0,
    Actor = 1,
    Item = 2,
    Character = 3,
    UserDefined1 = 4,
    UserDefined2 = 5,
    UserDefined3 = 6,
    UserDefined4 = 7,
    UserDefined5 = 8,
    EncounterParams = 9,
    ESpawnType_MAX = 10,
};

enum class ESpawnVisibility {
    DontCare = 0,
    OutOfSight = 1,
    InView = 2,
    InFieldOfView_OutOfSight = 3,
    ESpawnVisibility_MAX = 4,
};

namespace ESplineAttachType {
    enum Type {
        LocationOnly = 0,
        RotationOnly = 1,
        LocationAndRotation = 2,
        ESplineAttachType_MAX = 3,
    };
}

namespace ESplineAttachmentRule {
    enum Type {
        Start = 0,
        End = 1,
        Closest = 2,
        CustomTime = 3,
        ESplineAttachmentRule_MAX = 4,
    };
}

namespace ESplineEaseType {
    enum Type {
        NoEase = 0,
        EaseByTime = 1,
        ESplineEaseType_MAX = 2,
    };
}

namespace ESplineMovementDirection {
    enum Type {
        Forward = 0,
        Backward = 1,
        ESplineMovementDirection_MAX = 2,
    };
}

enum class EStageAction {
    Push = 0,
    Set = 1,
    Pop = 2,
    EStageAction_MAX = 3,
};

enum class EStatementOp {
    GreaterThan = 0,
    LessThan = 1,
    GreaterThanEqual = 2,
    LessThanEqual = 3,
    Equal = 4,
    NotEqual = 5,
    Increment = 6,
    Decrement = 7,
    Assign = 8,
    EStatementOp_MAX = 9,
};

enum class EStatementValue {
    Constant = 0,
    Variable = 1,
    Condition = 2,
    EStatementValue_MAX = 3,
};

enum class ESurfaceOrientRotationMode {
    PitchAndRoll = 0,
    PitchOnly = 1,
    ESurfaceOrientRotationMode_MAX = 2,
};

enum class ESurfaceOrientTraceDirection {
    ActorX = 0,
    ActorY = 1,
    ActorZ = 2,
    ESurfaceOrientTraceDirection_MAX = 3,
};

enum class ESwimCameraState {
    Emerged = 0,
    Emerging = 1,
    Submerged = 2,
    Submerging = 3,
    ESwimCameraState_MAX = 4,
};

enum class ESwimmingStateMethod {
    CurrentState = 0,
    Calculated = 1,
    ESwimmingStateMethod_MAX = 2,
};

enum class ESwimmingType {
    Surface = 0,
    Underwater = 1,
    None = 2,
    ESwimmingType_MAX = 3,
};

enum class ETPSAimType {
    None = 0,
    Aim = 1,
    Scope = 2,
    ETPSAimType_MAX = 3,
};

enum class ETPSCameraOrientation {
    Undefined = 0,
    Left = 1,
    Right = 2,
    ETPSCameraOrientation_MAX = 3,
};

enum class ETagLocation {
    Character = 0,
    Anim = 1,
    TacticalPoint = 2,
    BestOwningCharacter = 3,
    ETagLocation_MAX = 4,
};

enum class ETargetType {
    Any = 0,
    Camera = 1,
    ETargetType_MAX = 2,
};

enum class ETileDirection {
    None = 0,
    North = 1,
    East = 2,
    South = 4,
    West = 8,
    ETileDirection_MAX = 9,
};

enum class ETileFlags {
    AllowSpawns = 1,
    AllowQuests = 2,
    NoNavValidate = 4,
    AllFlags = 255,
    ETileFlags_MAX = 256,
};

enum class ETileState {
    Uninitialized = 0,
    GeneratingNavmesh = 1,
    Initialized = 2,
    ETileState_MAX = 3,
};

enum class ETileVisibility {
    None = 0,
    Visible = 1,
    NotVisible = 2,
    ETileVisibility_MAX = 3,
};

enum class ETimeDilationMode {
    Enabled = 0,
    AnimationOnly = 1,
    Disabled = 2,
    ETimeDilationMode_MAX = 3,
};

enum class ETrackingMode {
    LookTargets = 0,
    Viewpoint = 1,
    ETrackingMode_MAX = 2,
};

enum class ETraitPointModType {
    Stat = 0,
    Equipment = 1,
    None = 2,
    ETraitPointModType_MAX = 3,
};

enum class ETweenRoot {
    ActorPosition = 0,
    RootNodePosition = 1,
    ETweenRoot_MAX = 2,
};

enum class EUIEaseType {
    EaseIn = 0,
    EaseOut = 1,
    EaseInOut = 2,
    SmoothCD = 3,
    EUIEaseType_MAX = 4,
};

enum class EUsableActivationType {
    Press = 0,
    PressAndNoHold = 1,
    Hold = 2,
    BothHoldAndPress = 3,
    Release = 4,
    DoublePress = 5,
    BothSingleAndDoublePress = 6,
    BothDoublePressAndHold = 7,
    SingleDoubleAndHold = 8,
    EUsableActivationType_MAX = 9,
};

enum class EValidationShapeMethod {
    Static = 0,
    ConvergeLoc = 1,
    EValidationShapeMethod_MAX = 2,
};

enum class EVarType {
    None = 0,
    Bool = 1,
    Int = 2,
    Float = 3,
    Name = 4,
    EVarType_MAX = 5,
};

enum class EVaultDirectionType {
    Actor = 0,
    Input = 1,
    EVaultDirectionType_MAX = 2,
};

enum class EVaultQueryType {
    Walking = 0,
    Swimming = 1,
    EVaultQueryType_MAX = 2,
};

enum class EVaultType {
    VaultOver = 0,
    VaultUp = 1,
    EVaultType_MAX = 2,
};

enum class EVelocityType {
    Full = 0,
    Horizontal = 1,
    Vertical = 2,
    EVelocityType_MAX = 3,
};

enum class EVideoDeviceVendor {
    UNKNOWN = 0,
    NVIDIA = 1,
    AMD = 2,
    INTEL = 3,
    EVideoDeviceVendor_MAX = 4,
};

enum class EVisState {
    Unknown = 0,
    DontCare = 1,
    Visible = 2,
    NotVisible = 3,
    LostSight = 4,
    EVisState_MAX = 5,
};

enum class EVitalityInitialValue {
    Zero = 0,
    Max = 1,
};

enum class EWallCheckType {
    Full = 0,
    Horizontal = 1,
    Vertical = 2,
    None = 3,
    EWallCheckType_MAX = 4,
};

enum class EWaterSurfaceDirection {
    On = 0,
    Above = 1,
    Below = 2,
    EWaterSurfaceDirection_MAX = 3,
};

enum class EWaterSurfaceTraversalType {
    Emerge = 0,
    Submerge = 1,
    EWaterSurfaceTraversalType_MAX = 2,
};

enum class EWeaponAffinityType {
    Bonus = 0,
    Modifier = 1,
    EWeaponAffinityType_MAX = 2,
};

enum class EWeaponPhantomCollisionCheckMethod {
    ClosestPoint = 0,
    Trace = 1,
    EndToEnd = 2,
    EWeaponPhantomCollisionCheckMethod_MAX = 3,
};

enum class EWeaponPhantomGeometryType {
    Optional = 0,
    Required = 1,
    Exclude = 2,
    EWeaponPhantomGeometryType_MAX = 3,
};

enum class EWeaponPhantomReplicationMode {
    ServerAuthoritative = 0,
    ClientAuthoritative = 1,
    EWeaponPhantomReplicationMode_MAX = 2,
};

enum class EWeaponPhantomType {
    Dynamic = 0,
    Discrete = 1,
    EWeaponPhantomType_MAX = 2,
};

enum class EWoundedState {
    None = 0,
    Wounded = 1,
    Reviving = 2,
    EWoundedState_MAX = 3,
};

enum class EYesNo {
    Yes = 0,
    No = 1,
    DontCare = 2,
    EYesNo_MAX = 3,
};

enum class HitReactionType {
    Flinch = 0,
    Impact = 1,
    HitLocationDestroyed = 2,
    KnockBack = 3,
    Death = 4,
    DeathKnockBack = 5,
    None = 6,
    HitReactionType_MAX = 7,
};

enum class InputFilterMethod {
    Both = 0,
    ControllerOnly = 1,
    KeyboardOnly = 2,
    InputFilterMethod_MAX = 3,
};

