#ifndef UE4SS_SDK_Remnant_HPP
#define UE4SS_SDK_Remnant_HPP

#include "Remnant_enums.hpp"

struct FAccountAwardInstance
{
    TSubclassOf<class UAccountAward> AccountAward;                                    // 0x0000 (size: 0x8)
    bool bHasBeenAwarded;                                                             // 0x0008 (size: 0x1)
    bool bIsInitialAward;                                                             // 0x0009 (size: 0x1)

}; // Size: 0x10

struct FAccountCurrencyInstance
{
    TSubclassOf<class AItem> CurrencyType;                                            // 0x0000 (size: 0x8)
    int32 Quantity;                                                                   // 0x0008 (size: 0x4)

}; // Size: 0x10

struct FActionPing
{
    FVector Location;                                                                 // 0x0000 (size: 0x18)
    float Duration;                                                                   // 0x0018 (size: 0x4)
    EGamePingType PingType;                                                           // 0x001C (size: 0x1)
    class UPingSubContext* SubContext;                                                // 0x0020 (size: 0x8)
    bool ShouldSpawnPingActor;                                                        // 0x0028 (size: 0x1)
    class AActor* PingOwner;                                                          // 0x0030 (size: 0x8)
    class AActor* Target;                                                             // 0x0038 (size: 0x8)
    class AActor* SpawnedPingActor;                                                   // 0x0040 (size: 0x8)
    ETailType TailType;                                                               // 0x0048 (size: 0x1)
    TSubclassOf<class UEmote> Emote;                                                  // 0x0050 (size: 0x8)
    FTimerHandle PingTimerHandle;                                                     // 0x0058 (size: 0x8)

}; // Size: 0x60

struct FAddModPowerParams
{
    EEquipmentTarget EquipmentTarget;                                                 // 0x0000 (size: 0x1)
    class AActor* TargetActor;                                                        // 0x0008 (size: 0x8)
    float Damage;                                                                     // 0x0010 (size: 0x4)
    float BonusModPowerMod;                                                           // 0x0014 (size: 0x4)
    FName TargetSlotNameID;                                                           // 0x0018 (size: 0x8)
    bool FillActiveMods;                                                              // 0x0020 (size: 0x1)

}; // Size: 0x28

struct FArchetypeEntitlement
{
    TSubclassOf<class UArchetypeAward> Archetype;                                     // 0x0000 (size: 0x8)
    FEntitlementRequirements Requirements;                                            // 0x0008 (size: 0x10)

}; // Size: 0x18

struct FArchetypeNameCombo : public FTableRowBase
{
    TSoftClassPtr<UArchetype> ArchetypeA;                                             // 0x0008 (size: 0x30)
    TSoftClassPtr<UArchetype> ArchetypeB;                                             // 0x0038 (size: 0x30)
    FText ComboName;                                                                  // 0x0068 (size: 0x18)

}; // Size: 0x80

struct FArchetypeStartingTrait
{
    int32 StartingLevel;                                                              // 0x0000 (size: 0x4)
    TSoftClassPtr<UTrait> Trait;                                                      // 0x0008 (size: 0x30)

}; // Size: 0x38

struct FAssetPackageRedirection
{
    int32 CurrentPakId;                                                               // 0x0000 (size: 0x4)
    int32 RedirectedPakId;                                                            // 0x0004 (size: 0x4)
    TArray<FDirectoryPath> DirectoriesToRedirect;                                     // 0x0008 (size: 0x10)
    TArray<FSoftObjectPath> AssetsToRedirect;                                         // 0x0018 (size: 0x10)

}; // Size: 0x28

struct FBRBuffs
{
    FName RowName;                                                                    // 0x0000 (size: 0x8)
    int32 Level;                                                                      // 0x0008 (size: 0x4)
    int32 ActionID;                                                                   // 0x000C (size: 0x4)

}; // Size: 0x10

struct FBoardPositionInfo
{
    FBoardUserInfo SlotUserInfo;                                                      // 0x0000 (size: 0x10)
    FName SlotAttachName;                                                             // 0x0010 (size: 0x8)
    bool bSupportsDiagonalMovement;                                                   // 0x0018 (size: 0x1)
    class USceneComponent* SlotPosition;                                              // 0x0020 (size: 0x8)

}; // Size: 0x28

struct FBoardRow
{
    TArray<FBoardPositionInfo> BoardRow;                                              // 0x0000 (size: 0x10)

}; // Size: 0x10

struct FBoardRules
{
    int32 PiecesPerPlayer;                                                            // 0x0000 (size: 0x4)
    EBoardUser UserWithFirstMove;                                                     // 0x0004 (size: 0x1)
    int32 PlayerHasFirstMoveChance;                                                   // 0x0008 (size: 0x4)

}; // Size: 0xC

struct FBoardUserInfo
{
    EBoardUser CurrentPlayer;                                                         // 0x0000 (size: 0x1)
    class AActor* PieceActor;                                                         // 0x0008 (size: 0x8)

}; // Size: 0x10

struct FBookPage
{
    FText Text;                                                                       // 0x0000 (size: 0x18)
    class UTexture2D* Image;                                                          // 0x0018 (size: 0x8)
    bool NotifyOnRead;                                                                // 0x0020 (size: 0x1)
    int32 SubPage;                                                                    // 0x0024 (size: 0x4)
    int32 LorePage;                                                                   // 0x0028 (size: 0x4)

}; // Size: 0x30

struct FBossRushDataTableRow : public FTableRowBase
{
    FText DisplayName;                                                                // 0x0008 (size: 0x18)
    int32 Rarity;                                                                     // 0x0020 (size: 0x4)
    EBROptionCategory Category;                                                       // 0x0024 (size: 0x1)
    TSubclassOf<class UActionBase> ActionClass;                                       // 0x0028 (size: 0x8)
    class UConditionList* CharacterRequirementsToRoll;                                // 0x0030 (size: 0x8)
    FText Description;                                                                // 0x0038 (size: 0x18)

}; // Size: 0x50

struct FCachedAnalogInput
{
}; // Size: 0x28

struct FCachedItemInfo
{
    TSubclassOf<class AItem> CachedItemBP;                                            // 0x0000 (size: 0x8)
    TSoftClassPtr<AItem> SoftItemBP;                                                  // 0x0008 (size: 0x30)
    TSubclassOf<class UItemType> CachedItemType;                                      // 0x0038 (size: 0x8)
    TArray<FCachedItemInstanceData> CachedInstanceData;                               // 0x0040 (size: 0x10)
    FCachedItemInstanceData ExceptionInstanceDataMin;                                 // 0x0050 (size: 0xC)
    FCachedItemInstanceData ExceptionInstanceDataMax;                                 // 0x005C (size: 0xC)
    FValidateOverTimeInfo QuantityOverTime;                                           // 0x0068 (size: 0x14)

}; // Size: 0x80

struct FCachedItemInstanceData
{
}; // Size: 0xC

struct FCachedPotentialMovePieceInfo
{
    class AActor* MovePieceVisualActor;                                               // 0x0000 (size: 0x8)
    FGraphPosition Position;                                                          // 0x0008 (size: 0x8)
    FGraphPosition RootPosition;                                                      // 0x0010 (size: 0x8)
    FVector WorldPosition;                                                            // 0x0018 (size: 0x18)

}; // Size: 0x30

struct FCachedProgressionInfo
{
    FValidateOverTimeInfo ExperienceOverTime;                                         // 0x001C (size: 0x14)

}; // Size: 0x30

struct FCachedTraitInfo
{
    TSubclassOf<class UTrait> CachedTraitBP;                                          // 0x0000 (size: 0x8)
    TSoftClassPtr<UTrait> SoftTraitBP;                                                // 0x0008 (size: 0x30)

}; // Size: 0x48

struct FCachedUserPiecePositions
{
    TArray<FGraphPosition> PiecePositions;                                            // 0x0000 (size: 0x10)

}; // Size: 0x10

struct FCachedValidationInfo
{
    TMap<class TSubclassOf<AItem>, class FCachedItemInfo> CachedItems;                // 0x0000 (size: 0x50)
    TMap<class TSubclassOf<UTrait>, class FCachedTraitInfo> CachedTraits;             // 0x0050 (size: 0x50)
    FCachedProgressionInfo CachedProgression;                                         // 0x00A0 (size: 0x30)

}; // Size: 0xD0

struct FCursorSettings
{
    float Acceleration;                                                               // 0x0000 (size: 0x4)
    float MaxSpeed;                                                                   // 0x0004 (size: 0x4)
    float SpeedFloor;                                                                 // 0x0008 (size: 0x4)
    float DeadZone;                                                                   // 0x000C (size: 0x4)
    EAnalogCursorMovementMode CursorMovementMode;                                     // 0x0010 (size: 0x1)
    int32 DoubleClickDelay;                                                           // 0x0014 (size: 0x4)
    float SlowdownAccelerationScalar;                                                 // 0x0018 (size: 0x4)
    float SlowdownAccelerationTimeout;                                                // 0x001C (size: 0x4)
    float GravityIdleDelay;                                                           // 0x0020 (size: 0x4)
    float GravityDistanceToAnchorTolerance;                                           // 0x0024 (size: 0x4)
    float GravityMaxDistanceNormalized;                                               // 0x0028 (size: 0x4)
    float CursorTargetFrictionMod;                                                    // 0x002C (size: 0x4)
    float AnalogSnapThreshold;                                                        // 0x0030 (size: 0x4)
    int32 AnalogSnapWindow;                                                           // 0x0034 (size: 0x4)
    int32 AnalogSnapToleranceTime;                                                    // 0x0038 (size: 0x4)
    int32 AnalogPostSnapCooldown;                                                     // 0x003C (size: 0x4)
    float AnalogSnapAngleToDistanceWeight;                                            // 0x0040 (size: 0x4)
    float AnalogSnapAngleRange;                                                       // 0x0044 (size: 0x4)
    float AnalogSnapMaxDistanceNormalized;                                            // 0x0048 (size: 0x4)
    float AnalogSnapMinDistance;                                                      // 0x004C (size: 0x4)
    float RepeatSnapThresholdMod;                                                     // 0x0050 (size: 0x4)
    float RepeatSnapTimeout;                                                          // 0x0054 (size: 0x4)
    bool bLerpOnManualSnap;                                                           // 0x0058 (size: 0x1)
    bool bLerpOnControllerSnap;                                                       // 0x0059 (size: 0x1)
    float LerpOnSnapSpeedRelative;                                                    // 0x005C (size: 0x4)
    int32 MinLerpFrames;                                                              // 0x0060 (size: 0x4)
    EAnalogCursorMovementMode CursorLerpMovementMode;                                 // 0x0064 (size: 0x1)

}; // Size: 0x68

struct FEmoteIconState
{
    TSubclassOf<class UEmote> Emote;                                                  // 0x0000 (size: 0x8)
    class UTexture2D* Icon;                                                           // 0x0008 (size: 0x8)
    TArray<FName> Reasons;                                                            // 0x0010 (size: 0x10)

}; // Size: 0x20

struct FEncounterWave
{
    FName NameID;                                                                     // 0x0000 (size: 0x8)
    FName InvokeEventOnWaveStart;                                                     // 0x0008 (size: 0x8)
    FName InvokeEventOnWaveComplete;                                                  // 0x0010 (size: 0x8)
    float StartDelayMin;                                                              // 0x0018 (size: 0x4)
    float StartDelayMax;                                                              // 0x001C (size: 0x4)
    TArray<FName> SpawnTags;                                                          // 0x0020 (size: 0x10)

}; // Size: 0x30

struct FEntitlementInstance
{
    TSubclassOf<class UAccountAward> AccountAward;                                    // 0x0000 (size: 0x8)
    TSubclassOf<class UEntitlementType> Entitlement;                                  // 0x0008 (size: 0x8)

}; // Size: 0x10

struct FEntitlementRequirements
{
    TArray<class TSubclassOf<UEntitlementType>> Entitlements;                         // 0x0000 (size: 0x10)

}; // Size: 0x10

struct FEventRegionCharacter
{
    class APlayerController* Controller;                                              // 0x0000 (size: 0x8)
    class ARemnantCharacter* Character;                                               // 0x0008 (size: 0x8)

}; // Size: 0x10

struct FFeedData
{
    FName RowName;                                                                    // 0x0000 (size: 0x8)
    int32 FedLevel;                                                                   // 0x0008 (size: 0x4)

}; // Size: 0xC

struct FFeedRatios
{
    FName RowName;                                                                    // 0x0000 (size: 0x8)
    TArray<FName> StatNames;                                                          // 0x0008 (size: 0x10)
    float FeedRatio;                                                                  // 0x0018 (size: 0x4)

}; // Size: 0x20

struct FGenericDropInfo
{
    bool HasTarget;                                                                   // 0x0000 (size: 0x1)
    class AActor* Target;                                                             // 0x0008 (size: 0x8)
    bool TargetIsHost;                                                                // 0x0010 (size: 0x1)
    FSpawnList CachedSpawnList;                                                       // 0x0018 (size: 0x10)

}; // Size: 0x28

struct FGunObstructionParameters
{
    float Radius;                                                                     // 0x0000 (size: 0x4)
    float Distance;                                                                   // 0x0004 (size: 0x4)
    bool bTraceComplex;                                                               // 0x0008 (size: 0x1)
    TEnumAsByte<ECollisionChannel> TraceChannel;                                      // 0x0009 (size: 0x1)
    FVector UpwardTraceLocation;                                                      // 0x0010 (size: 0x18)
    FVector BaseTraceLocation;                                                        // 0x0028 (size: 0x18)
    FVector DownwardTraceLocation;                                                    // 0x0040 (size: 0x18)
    FVector MaleOffsets;                                                              // 0x0058 (size: 0x18)
    FVector RelativeTraceOffset;                                                      // 0x0070 (size: 0x18)
    FVector LeftAdditionalTraceOffset;                                                // 0x0088 (size: 0x18)

}; // Size: 0xA0

struct FInitialItemInfo
{
}; // Size: 0xC

struct FItemEntitlement
{
    TSubclassOf<class UItemAward> Item;                                               // 0x0000 (size: 0x8)
    bool bAllowRevoke;                                                                // 0x0008 (size: 0x1)
    FEntitlementRequirements Requirements;                                            // 0x0010 (size: 0x10)

}; // Size: 0x20

struct FLoadableModAsset
{
    FName AssetName;                                                                  // 0x0000 (size: 0x8)
    FSoftObjectPath Asset;                                                            // 0x0008 (size: 0x20)
    TSoftClassPtr<UObject> AssetClass;                                                // 0x0028 (size: 0x30)
    class UObject* Reference;                                                         // 0x0058 (size: 0x8)
    UClass* ClassReference;                                                           // 0x0060 (size: 0x8)

}; // Size: 0x68

struct FLoadoutRecord
{
    class ULoadoutTemplate* Template;                                                 // 0x0000 (size: 0x8)
    TArray<FLoadoutRecordEntry> Entries;                                              // 0x0008 (size: 0x10)
    FText DisplayName;                                                                // 0x0018 (size: 0x18)

}; // Size: 0x30

struct FLoadoutRecordEntry
{
    int32 Level;                                                                      // 0x0000 (size: 0x4)
    int32 Index;                                                                      // 0x0004 (size: 0x4)
    TSoftClassPtr<UObject> ItemClass;                                                 // 0x0008 (size: 0x30)
    class ULoadoutSlot* Slot;                                                         // 0x0038 (size: 0x8)

}; // Size: 0x40

struct FLoadoutTemplateSlot
{
    class ULoadoutTemplate* Template;                                                 // 0x0000 (size: 0x8)
    int32 NumRecords;                                                                 // 0x0008 (size: 0x4)

}; // Size: 0x10

struct FLootContainerItem
{
    TSubclassOf<class AItem> ItemBP;                                                  // 0x0000 (size: 0x8)
    uint8 Quantity;                                                                   // 0x0008 (size: 0x1)

}; // Size: 0x10

struct FLoreImageSetData
{
    class UImageSet* ImageSet;                                                        // 0x0000 (size: 0x8)

}; // Size: 0x28

struct FLorePage
{
    FText Text;                                                                       // 0x0000 (size: 0x18)
    class UTexture2D* Image;                                                          // 0x0018 (size: 0x8)
    FSoftSoundGunfire Audio;                                                          // 0x0020 (size: 0x30)
    bool NotifyOnRead;                                                                // 0x0050 (size: 0x1)
    FName NotifyQuestNameID;                                                          // 0x0054 (size: 0x8)
    FName NotifyQuestEvent;                                                           // 0x005C (size: 0x8)
    int32 SubPage;                                                                    // 0x0064 (size: 0x4)
    TMap<class FName, class FLoreTokenPair> AltModeTokens;                            // 0x0068 (size: 0x50)
    class UTexture2D* AltModeImage;                                                   // 0x00B8 (size: 0x8)

}; // Size: 0xC0

struct FLoreTokenPair
{
    TMap<class ELoreTextMode, class FText> TokenPairs;                                // 0x0000 (size: 0x50)

}; // Size: 0x50

struct FOnlineSessionDetailsRemnant
{
    ERemnantCharacterType CharacterType;                                              // 0x0000 (size: 0x1)
    int32 PowerLevel;                                                                 // 0x0004 (size: 0x4)
    int32 Difficulty;                                                                 // 0x0008 (size: 0x4)
    EQuestMode GameMode;                                                              // 0x000C (size: 0x1)
    int32 NumPlayers;                                                                 // 0x0010 (size: 0x4)
    FName CheckpointBiome;                                                            // 0x0014 (size: 0x8)
    FText CheckpointLabel;                                                            // 0x0020 (size: 0x18)
    TSoftObjectPtr<UTexture2D> CheckpointImage;                                       // 0x0038 (size: 0x30)
    EMatchmakingPlatform Platform;                                                    // 0x0068 (size: 0x1)
    bool CrossplayEnabled;                                                            // 0x0069 (size: 0x1)
    EMatchmakingRegions MatchmakingRegion;                                            // 0x006A (size: 0x1)

}; // Size: 0x70

struct FPersistentBuff
{
    FSoftClassPath ActionClass;                                                       // 0x0000 (size: 0x20)
    float RemainingTime;                                                              // 0x0020 (size: 0x4)
    int32 Level;                                                                      // 0x0024 (size: 0x4)
    TMap<FName, int32> SavedMetaData;                                                 // 0x0028 (size: 0x50)

}; // Size: 0x80

struct FPlayerSpawnPrerequisites
{
    int16 NumLoadedQuestsRequired;                                                    // 0x0000 (size: 0x2)
    int16 NumReadyQuestsRequired;                                                     // 0x0002 (size: 0x2)
    int16 NumReadyZonesRequired;                                                      // 0x0004 (size: 0x2)

}; // Size: 0x28

struct FPlayerTravelContext
{
    TWeakObjectPtr<class ARemnantPlayerController> Player;                            // 0x0014 (size: 0x8)
    TWeakObjectPtr<class AZoneActor> ZoneActor;                                       // 0x001C (size: 0x8)
    TWeakObjectPtr<class UZoneLinkComponent> LinkComponent;                           // 0x00B8 (size: 0x8)
    TWeakObjectPtr<class ASpawnPoint> LinkSpawnPoint;                                 // 0x00C0 (size: 0x8)

}; // Size: 0xD0

struct FPotentialBuff
{
    FName RowName;                                                                    // 0x0000 (size: 0x8)
    float RollWeight;                                                                 // 0x0008 (size: 0x4)

}; // Size: 0xC

struct FPotentialRoll
{
    FName RowName;                                                                    // 0x0000 (size: 0x8)
    float RollWeight;                                                                 // 0x0008 (size: 0x4)

}; // Size: 0xC

struct FPrimaryPingInfo
{
    FName SoundSetID;                                                                 // 0x0000 (size: 0x8)
    class UTexture2D* WorldIcon;                                                      // 0x0008 (size: 0x8)
    FColor WorldObjectColor;                                                          // 0x0010 (size: 0x4)

}; // Size: 0x18

struct FPrismSegment
{
    FName RowName;                                                                    // 0x0000 (size: 0x8)
    int32 Level;                                                                      // 0x0008 (size: 0x4)
    int32 ActionID;                                                                   // 0x000C (size: 0x4)
    class UObject* ResolvedCDODataObject;                                             // 0x0020 (size: 0x8)

}; // Size: 0x28

struct FPrismStoneDataTableRow : public FTableRowBase
{
    FText DisplayName;                                                                // 0x0008 (size: 0x18)
    TSoftClassPtr<UObject> ClassObject;                                               // 0x0020 (size: 0x30)
    int32 Rarity;                                                                     // 0x0050 (size: 0x4)
    EPrismSegmentCategory Category;                                                   // 0x0054 (size: 0x1)
    bool ComboSegment;                                                                // 0x0055 (size: 0x1)
    TSoftClassPtr<UActionBase> ActionClass;                                           // 0x0058 (size: 0x30)
    class UConditionList* PrismRequirementsToRoll;                                    // 0x0088 (size: 0x8)
    class UConditionList* CharacterRequirementsToRoll;                                // 0x0090 (size: 0x8)
    bool RowOverridesRequirementEntries;                                              // 0x0098 (size: 0x1)
    FText Description;                                                                // 0x00A0 (size: 0x18)

}; // Size: 0xB8

struct FQuestTileDependency
{
    FName RelativeTileNameID;                                                         // 0x0000 (size: 0x8)
    int32 MinDistance;                                                                // 0x0008 (size: 0x4)
    int32 MaxDistance;                                                                // 0x000C (size: 0x4)

}; // Size: 0x10

struct FQueuedExceptionInfo
{
    FCachedItemInfo QueuedItemInfo;                                                   // 0x0008 (size: 0x80)
    FCachedTraitInfo QueuedTraitInfo;                                                 // 0x0088 (size: 0x48)
    FCachedProgressionInfo QueuedProgressionInfo;                                     // 0x00D0 (size: 0x30)
    TArray<FInitialItemInfo> InitialInfoList;                                         // 0x0100 (size: 0x10)
    FTimerHandle ExceptionTimeOutHandle;                                              // 0x0110 (size: 0x8)

}; // Size: 0x118

struct FRadialShortcut
{
    FName Radial;                                                                     // 0x0000 (size: 0x8)
    int32 Slot;                                                                       // 0x0008 (size: 0x4)
    TSubclassOf<class AItem> ItemBP;                                                  // 0x0010 (size: 0x8)

}; // Size: 0x18

struct FRemnantCharacterStatData : public FStatData
{
    int32 ExperienceValue;                                                            // 0x0008 (size: 0x4)
    int32 HealthMax;                                                                  // 0x000C (size: 0x4)
    int32 HealthMaxMod;                                                               // 0x0010 (size: 0x4)
    float HealthRegen;                                                                // 0x0014 (size: 0x4)
    int32 StaminaMax;                                                                 // 0x0018 (size: 0x4)
    float StaminaRegen;                                                               // 0x001C (size: 0x4)
    float StaminaRegenDelay;                                                          // 0x0020 (size: 0x4)
    int32 WoundedHealthMax;                                                           // 0x0024 (size: 0x4)
    float WoundedHealthRegen;                                                         // 0x0028 (size: 0x4)
    float WoundedReviveSpeed;                                                         // 0x002C (size: 0x4)
    int32 Damage;                                                                     // 0x0030 (size: 0x4)
    int32 DamageMod;                                                                  // 0x0034 (size: 0x4)
    int32 Defense;                                                                    // 0x0038 (size: 0x4)

}; // Size: 0x40

struct FRemnantClientInventoryChangeInfo
{
}; // Size: 0x18

struct FRemnantMaterialParam
{
    ERemnantMaterialInputType InputType;                                              // 0x0000 (size: 0x1)
    float ScalarValue;                                                                // 0x0004 (size: 0x4)
    FLinearColor ColorValue;                                                          // 0x0008 (size: 0x10)
    class UCurveFloat* ScalarCurveFilter;                                             // 0x0018 (size: 0x8)
    class UCurveLinearColor* ColorCurveFilter;                                        // 0x0020 (size: 0x8)
    ERemnantWeaponMaterialParameterType OutputType;                                   // 0x0028 (size: 0x1)
    int32 MaterialIndex;                                                              // 0x002C (size: 0x4)
    FString ParamName;                                                                // 0x0030 (size: 0x10)

}; // Size: 0x40

struct FRemnantQuestBreadcrumb
{
    FName NameID;                                                                     // 0x0000 (size: 0x8)
    FName Waypoint;                                                                   // 0x0008 (size: 0x8)
    FName Objective;                                                                  // 0x0010 (size: 0x8)
    FName Objective2;                                                                 // 0x0018 (size: 0x8)
    bool Secondary;                                                                   // 0x0020 (size: 0x1)
    bool CanSkip;                                                                     // 0x0021 (size: 0x1)
    bool RequireAllSecondaryComplete;                                                 // 0x0022 (size: 0x1)
    TSoftClassPtr<AItem> RequiredQuestItemBP;                                         // 0x0028 (size: 0x30)
    bool SuperHack;                                                                   // 0x0058 (size: 0x1)

}; // Size: 0x60

struct FRemnantQuestBreadcrumbInfo
{
    bool Visited;                                                                     // 0x0000 (size: 0x1)
    bool HasRequirements;                                                             // 0x0001 (size: 0x1)

}; // Size: 0x2

struct FRemnantQuestEntityInfo
{
    FSpawnEntry SpawnEntry;                                                           // 0x0000 (size: 0x80)
    FPersistenceKey Key;                                                              // 0x0080 (size: 0x10)
    bool Destroyed;                                                                   // 0x0090 (size: 0x1)
    int32 Seed;                                                                       // 0x0094 (size: 0x4)
    TWeakObjectPtr<class AActor> Actor;                                               // 0x0098 (size: 0x8)

}; // Size: 0xA8

struct FRemnantQuestEntry
{
    FString ID;                                                                       // 0x0000 (size: 0x10)
    int32 ManualOrderID;                                                              // 0x0010 (size: 0x4)
    FText Label;                                                                      // 0x0018 (size: 0x18)
    FText Description;                                                                // 0x0030 (size: 0x18)
    TSoftObjectPtr<UTexture2D> Icon;                                                  // 0x0048 (size: 0x30)
    TSoftClassPtr<ARemnantQuest> QuestBP;                                             // 0x0078 (size: 0x30)
    ERemnantQuestType Type;                                                           // 0x00A8 (size: 0x1)
    ERemnantQuestRarity Rarity;                                                       // 0x00A9 (size: 0x1)
    TArray<FName> QuestTags;                                                          // 0x00B0 (size: 0x10)
    TArray<FName> ParentQuestTags;                                                    // 0x00C0 (size: 0x10)
    int32 MaxUsageCount;                                                              // 0x00D0 (size: 0x4)
    bool IsOneShot;                                                                   // 0x00D4 (size: 0x1)
    ERemnantQuestDebugState DebugState;                                               // 0x00D5 (size: 0x1)
    EQuestMode QuestGameMode;                                                         // 0x00D6 (size: 0x1)
    TSubclassOf<class UAccountAward> RequiredAward;                                   // 0x00D8 (size: 0x8)

}; // Size: 0xE8

struct FRemnantQuestReward
{
    ERemnantQuestRewardType RewardType;                                               // 0x0000 (size: 0x1)
    class ARemnantQuest* Quest;                                                       // 0x0008 (size: 0x8)
    int32 Experience;                                                                 // 0x0010 (size: 0x4)
    TArray<FRemnantQuestRewardItem> Items;                                            // 0x0018 (size: 0x10)
    bool bAutoEquip;                                                                  // 0x0028 (size: 0x1)
    bool bSkipDuplicates;                                                             // 0x0029 (size: 0x1)
    bool bIsArchetype;                                                                // 0x002A (size: 0x1)
    bool bSaveOnAward;                                                                // 0x002B (size: 0x1)
    FSpawnList QuestRewards;                                                          // 0x0030 (size: 0x10)
    TArray<int32> ClearedLoot;                                                        // 0x0040 (size: 0x10)

}; // Size: 0x50

struct FRemnantQuestRewardItem
{
    int32 ItemId;                                                                     // 0x0000 (size: 0x4)
    int32 Quantity;                                                                   // 0x0004 (size: 0x4)
    int32 NewLevel;                                                                   // 0x0008 (size: 0x4)
    int32 QuestRewardIndex;                                                           // 0x000C (size: 0x4)
    TSubclassOf<class AItem> ItemBP;                                                  // 0x0010 (size: 0x8)

}; // Size: 0x20

struct FSavedEquipmentVisual
{
    FSoftClassPath EquipmentPath;                                                     // 0x0000 (size: 0x20)
    FSoftClassPath SkinEquipmentPath;                                                 // 0x0020 (size: 0x20)
    uint8 EquipmentLevel;                                                             // 0x0040 (size: 0x1)

}; // Size: 0x48

struct FSkyboxModifierVolumeInfo
{
    class AActor* ModifierVolume;                                                     // 0x0000 (size: 0x8)
    TArray<class AActor*> PlayersInVolume;                                            // 0x0008 (size: 0x10)

}; // Size: 0x18

struct FSmartAmmo
{
    TSoftClassPtr<AItem> AmmoType;                                                    // 0x0000 (size: 0x30)
    float QuantityRef;                                                                // 0x0030 (size: 0x4)
    float Scalar;                                                                     // 0x0034 (size: 0x4)
    int32 QuantityMin;                                                                // 0x0038 (size: 0x4)
    int32 QuantityMax;                                                                // 0x003C (size: 0x4)

}; // Size: 0x40

struct FSpawnTableOverrideParams : public FTableRowBase
{
    TSoftObjectPtr<USpawnTable> InitialTable;                                         // 0x0008 (size: 0x30)
    TSoftObjectPtr<USpawnTable> OverrideTable;                                        // 0x0038 (size: 0x30)
    TArray<FName> SpawnTags;                                                          // 0x0068 (size: 0x10)
    bool bCheckOverrideMode;                                                          // 0x0078 (size: 0x1)
    TArray<EQuestMode> OverrideModes;                                                 // 0x0080 (size: 0x10)
    bool bCheckOverrideRootQuest;                                                     // 0x0090 (size: 0x1)
    TSoftClassPtr<ARemnantQuest> OverrideRootQuest;                                   // 0x0098 (size: 0x30)

}; // Size: 0xC8

struct FTacticalGraphPath
{
    TArray<FAITacticalPoint> Points;                                                  // 0x0000 (size: 0x10)

}; // Size: 0x10

struct FTacticalGraphQuery
{
    TSubclassOf<class UTacticalGraphQueryParams> Params;                              // 0x0010 (size: 0x8)
    FTacticalGraphPath Result;                                                        // 0x0018 (size: 0x10)

}; // Size: 0x28

struct FTraitOrderRow : public FTableRowBase
{
    TSoftClassPtr<UTrait> Trait;                                                      // 0x0008 (size: 0x30)

}; // Size: 0x38

struct FTraitSortPriorityField
{
    ETraitSortType SortType;                                                          // 0x0000 (size: 0x1)
    int32 SortPriority;                                                               // 0x0004 (size: 0x4)

}; // Size: 0x8

struct FTwitchActiveSessionDetails
{
    bool ValidSession;                                                                // 0x0000 (size: 0x1)
    FString ConnectedUser;                                                            // 0x0008 (size: 0x10)
    bool UserIsLiveAndPlaying;                                                        // 0x0018 (size: 0x1)
    FString ActiveJWT;                                                                // 0x0030 (size: 0x10)

}; // Size: 0x68

struct FValidateOverTimeInfo
{
}; // Size: 0x14

struct FValidationRule
{
    class UValidationTableEntry* ValidationEntry;                                     // 0x0000 (size: 0x8)

}; // Size: 0x8

struct FValidationSearchEntry
{
    TSubclassOf<class UItemType> ItemType;                                            // 0x0008 (size: 0x8)
    TSubclassOf<class AItem> ItemClass;                                               // 0x0010 (size: 0x8)
    TSubclassOf<class UTrait> TraitClass;                                             // 0x0018 (size: 0x8)

}; // Size: 0x20

struct FZoneLinkInfo
{
    class AActor* LinkActor;                                                          // 0x0000 (size: 0x8)
    int32 ZoneID;                                                                     // 0x0008 (size: 0x4)
    FName NameID;                                                                     // 0x000C (size: 0x8)
    FName WorldMapID;                                                                 // 0x0014 (size: 0x8)
    FName Category;                                                                   // 0x001C (size: 0x8)
    FText Label;                                                                      // 0x0028 (size: 0x18)
    TSoftObjectPtr<UTexture2D> Image;                                                 // 0x0040 (size: 0x30)
    EZoneLinkType Type;                                                               // 0x0070 (size: 0x1)
    bool IsActive;                                                                    // 0x0071 (size: 0x1)
    bool IsMainPath;                                                                  // 0x0072 (size: 0x1)
    bool IsDisabled;                                                                  // 0x0073 (size: 0x1)
    bool CanBeRespawnLink;                                                            // 0x0074 (size: 0x1)
    bool Used;                                                                        // 0x0075 (size: 0x1)
    int32 TileID;                                                                     // 0x0078 (size: 0x4)
    FName DestinationZone;                                                            // 0x007C (size: 0x8)
    FName DestinationLink;                                                            // 0x0084 (size: 0x8)

}; // Size: 0x90

struct FZoneSkyBoxDef
{
    FVariableStatements ValidateStatements;                                           // 0x0000 (size: 0x10)
    TSoftObjectPtr<UWorld> SkyBox;                                                    // 0x0010 (size: 0x30)

}; // Size: 0x40

struct FZoneState
{
    EZoneStatus Status;                                                               // 0x0000 (size: 0x1)
    FVector LevelOffset;                                                              // 0x0008 (size: 0x18)
    TSoftObjectPtr<UWorld> SkyBox;                                                    // 0x0020 (size: 0x30)
    TArray<FMapGenAttribute> Attributes;                                              // 0x0050 (size: 0x10)

}; // Size: 0x60

struct FZoneTravelState
{
    EZoneTravelLock CurrentTravelLock;                                                // 0x0000 (size: 0x1)
    bool bIsZoneTravelPending;                                                        // 0x0001 (size: 0x1)
    float TravelCountdown;                                                            // 0x0004 (size: 0x4)
    class APlayerState* ExclusiveTravelMenuPlayer;                                    // 0x0008 (size: 0x8)
    bool bInitializingZones;                                                          // 0x0010 (size: 0x1)
    int32 NumZones;                                                                   // 0x0014 (size: 0x4)

}; // Size: 0x18

class AAITacticalGraphNode : public AAICustomTacticalPoint
{
    FName TacticalPointTag;                                                           // 0x02E0 (size: 0x8)
    FFloatRange RangeRestriction;                                                     // 0x02E8 (size: 0x10)
    bool bStitchNeighbors;                                                            // 0x02F8 (size: 0x1)
    bool bDeferStitchUntilRequested;                                                  // 0x02F9 (size: 0x1)
    bool bValidateJump;                                                               // 0x02FA (size: 0x1)
    float CapsuleRadius;                                                              // 0x02FC (size: 0x4)
    float CapsuleHalfHeight;                                                          // 0x0300 (size: 0x4)
    float JumpInitialOffset;                                                          // 0x0304 (size: 0x4)
    float GravityScale;                                                               // 0x0308 (size: 0x4)
    EAutoArcType ArcMethod;                                                           // 0x030C (size: 0x1)
    float ArcHeight;                                                                  // 0x0310 (size: 0x4)
    float JumpSpeed;                                                                  // 0x0314 (size: 0x4)
    float RetractDistance;                                                            // 0x0318 (size: 0x4)
    TArray<class AAITacticalGraphNode*> GeneratedNeighbors;                           // 0x0330 (size: 0x10)
    ETacticalGraphNodeStatus NodeStatus;                                              // 0x0340 (size: 0x1)

}; // Size: 0x348

class AArmor : public AEquipment
{
}; // Size: 0x668

class ACheckpoint : public AManagedActor
{

    void TransitionToMenu(class ARemnantCharacter* Character);
    void TransitionFromMenu(class ARemnantCharacter* Character);
    void RemoveTutorialPrompts(class ARemnantCharacter* Character);
    void OnUpgrade(class ARemnantCharacter* Character);
    void OnFinishActivation();
    void OnEndGrab(class ARemnantCharacter* Player);
    void OnBeginGrab(class ARemnantCharacter* Player);
    void OnBeginActivation();
    void OnActivate();
    void EndUseCheckpoint(class ARemnantCharacter* Character);
    bool CanCheckpointActivate();
    void BeginUseCheckpoint(class ARemnantCharacter* Character, bool WasSummoned);
}; // Size: 0x2B8

class ADragonHeart : public AUseableItem
{
    int32 NumCharges;                                                                 // 0x07C8 (size: 0x4)
    TSubclassOf<class AItem> UpgradeItemBP;                                           // 0x07D0 (size: 0x8)
    FName DHPool;                                                                     // 0x07D8 (size: 0x8)
    class UVitalityComponent* DHPoolComponent;                                        // 0x07E0 (size: 0x8)

    void VerifyQuantity();
    void Regenerate();
    void OnPoolValueChanged(class UVitalityComponent* PoolComponent);
    int32 GetMaxCurrentQuantity();
}; // Size: 0x7E8

class AEventRegion : public AActor
{
    class UPersistenceComponent* PersistenceComponent;                                // 0x0290 (size: 0x8)
    FName NameID;                                                                     // 0x0298 (size: 0x8)
    class UMusicSetAsset* MusicSet;                                                   // 0x02A0 (size: 0x8)
    EMusicState MusicState;                                                           // 0x02A8 (size: 0x1)
    bool AutoStartEvent;                                                              // 0x02A9 (size: 0x1)
    bool AutoEndEvent;                                                                // 0x02AA (size: 0x1)
    bool DisableCommitsWhenActive;                                                    // 0x02AB (size: 0x1)
    bool StartsActive;                                                                // 0x02AC (size: 0x1)
    bool Complete;                                                                    // 0x02AD (size: 0x1)
    bool RegionHasUniqueAggroGroup;                                                   // 0x02AE (size: 0x1)
    FEventRegionOnBegin OnBegin;                                                      // 0x02B0 (size: 0x10)
    void EventRegionDelegate();
    FEventRegionOnEnd OnEnd;                                                          // 0x02C0 (size: 0x10)
    void EventRegionDelegate();
    FEventRegionOnPlayerEnter OnPlayerEnter;                                          // 0x02D0 (size: 0x10)
    void EventRegionPlayerDelegate(FEventRegionCharacter Player);
    FEventRegionOnPlayerExit OnPlayerExit;                                            // 0x02E0 (size: 0x10)
    void EventRegionPlayerDelegate(FEventRegionCharacter Player);
    FEventRegionOnPlayerDead OnPlayerDead;                                            // 0x02F0 (size: 0x10)
    void EventRegionPlayerDelegate(FEventRegionCharacter Player);
    FEventRegionOnCharacterEnter OnCharacterEnter;                                    // 0x0300 (size: 0x10)
    void EventRegionCharacterDelegate(class ACharacterGunfire* Actor);
    FEventRegionOnCharacterExit OnCharacterExit;                                      // 0x0310 (size: 0x10)
    void EventRegionCharacterDelegate(class ACharacterGunfire* Actor);
    FEventRegionOnCharacterDead OnCharacterDead;                                      // 0x0320 (size: 0x10)
    void EventRegionCharacterDelegate(class ACharacterGunfire* Actor);
    FEventRegionOnUpdateActiveState OnUpdateActiveState;                              // 0x0330 (size: 0x10)
    void EventRegionDelegate();
    TArray<FEventRegionCharacter> Characters;                                         // 0x0340 (size: 0x10)
    TArray<class ACharacterGunfire*> NonPlayerCharacters;                             // 0x0350 (size: 0x10)
    bool Active;                                                                      // 0x0360 (size: 0x1)
    bool Locked;                                                                      // 0x0361 (size: 0x1)
    TArray<class APlayerController*> Players;                                         // 0x0368 (size: 0x10)
    TArray<class URemnantQuestComponent*> RegisteredRegionComponents;                 // 0x0380 (size: 0x10)

    void PlayerExit(class ARemnantCharacter* Character);
    void PlayerEnter(class ARemnantCharacter* Character);
    void OnRep_Players();
    void OnRep_Active();
    void OnPlayerDead_Internal(uint8 Reason, class ACharacterGunfire* Character, class AActor* Cause);
    void OnCharacterDead_Internal(uint8 Reason, class ACharacterGunfire* Character, class AActor* Cause);
    void LockEvent();
    bool IsPlayerInRegion(class APlayerController* Controller);
    bool IsLocked();
    bool IsLocalPlayerInRegion();
    bool IsComplete();
    bool IsCharacterInRegion(class ARemnantCharacter* Character);
    bool IsActive();
    bool HasUniqueAggroGroup();
    bool HasLocalPlayerVisited();
    TArray<class ACharacterGunfire*> GetNonPlayerCharacters();
    class ARemnantCharacter* GetFirstCharacter();
    class AEventRegion* GetEventRegionForActor(class AActor* Context, FName EventRegionNameID, const bool FirstResultFallback);
    class AEventRegion* GetEventRegionContainingActor(class AActor* Actor);
    TArray<FEventRegionCharacter> GetCharacters();
    void End();
    void CompleteEvent();
    void CharacterExit(class ACharacterGunfire* CharGunfire);
    void CharacterEnter(class ACharacterGunfire* CharGunfire);
    void Begin();
}; // Size: 0x390

class AExplorableMinimapModelRemnant : public AExplorableMinimapModel
{
    class AZoneActor* VisitedCoordinatesOwner;                                        // 0x06D8 (size: 0x8)

}; // Size: 0x6E0

class AFlashlight : public AUseableItem
{
    bool On;                                                                          // 0x07C8 (size: 0x1)
    float FlashThreshold;                                                             // 0x07CC (size: 0x4)
    float ChargeTimeMin;                                                              // 0x07D0 (size: 0x4)
    class UFlashlightLOSTaggingComponent* FlashLOSComp;                               // 0x07D8 (size: 0x8)
    class UPrimitiveComponent* OverlapComponent;                                      // 0x07E8 (size: 0x8)

    void ServerToggleFlashlight();
    void OnTurnedOn();
    void OnTurnedOff();
    void OnEndFlash();
    void OnBeginFlash();
    bool LightEndOverlap(class AActor* Actor);
    void LightBeginOverlap(class AActor* Actor);
    void ApplyChargeDelta(float Delta);
}; // Size: 0x7F0

class AGemBase : public AEquipmentMod
{

    void OnPostComputePrismStats(class AActor* OwningCharacter, int32 ComputeLevel);
    void OnComputePrismStats(class AActor* OwningCharacter, int32 ComputeLevel, int32 PrismMaxLevelReference);
    void ModifyPrismInspectInfo(int32 InspectLevel, FInspectInfo& Info, int32 PrismMaxLevelReference);
    TArray<FName> GetSimpleStatNamesForGem();
}; // Size: 0x520

class AGenericItem : public AItem
{
    class USpawnTable* RandomizedDrop;                                                // 0x04D8 (size: 0x8)
    TArray<FName> SpawnTags;                                                          // 0x04E0 (size: 0x10)
    EGenerationType GenerationType;                                                   // 0x04F0 (size: 0x1)
    bool UsePlayerLevel;                                                              // 0x04F1 (size: 0x1)
    FSpawnList CachedSpawnList;                                                       // 0x04F8 (size: 0x10)
    TArray<FGenericDropInfo> CachedSpawnInfo;                                         // 0x0508 (size: 0x10)
    bool bUseGeneratedObjectLabel;                                                    // 0x0518 (size: 0x1)
    bool bUseGeneratedObjectIcon;                                                     // 0x0519 (size: 0x1)
    bool bUseGeneratedObjectPickupSound;                                              // 0x051A (size: 0x1)
    bool bAddToInventory;                                                             // 0x051B (size: 0x1)
    bool bSaveOnAward;                                                                // 0x051C (size: 0x1)
    bool ForceSyncLoad;                                                               // 0x051D (size: 0x1)

    bool ValidatePickupHandled(class UInventoryComponent* Inventory);
    bool ValidateAddToInventory(class UInventoryComponent* Inventory);
    void OnRep_CachedSpawnInfo();
    void OnFinishedItemInit();
    bool HasMaxSpawnsForCharacter(class AActor* Actor);
    void HandleAward(class UInventoryComponent* Inventory, bool bForceNoSharing);
    int32 GetRewardItemLevel(class AActor* Receipient);
    void FinishSpawnInit();
    void ClientSetSpawnInfo(const TArray<FGenericDropInfo>& SpawnInfo);
}; // Size: 0x520

class ALootContainer : public AManagedActor
{
    FLootContainerOnGenerated OnGenerated;                                            // 0x02B8 (size: 0x10)
    void OnLootGenerated();
    FSpawnList SpawnList;                                                             // 0x02C8 (size: 0x10)
    TArray<FLootContainerItem> Items;                                                 // 0x02D8 (size: 0x10)
    bool IsGenerating;                                                                // 0x02E8 (size: 0x1)

    void OnSpawnListLoaded();
    void Generate(class USpawnTable* SpawnTable, const TArray<FName>& SpawnTags);
    void ClearItems();
}; // Size: 0x2F0

class ALoreItem : public AItem
{
    bool AutoOpenUI;                                                                  // 0x04D8 (size: 0x1)
    bool OverrideHideReadUI;                                                          // 0x04D9 (size: 0x1)
    TArray<FLorePage> Pages;                                                          // 0x04E0 (size: 0x10)
    TSoftObjectPtr<UImageSet> LoreImageSet;                                           // 0x04F0 (size: 0x30)

    void LoreNotify(class UObject* WorldContextObject, const FLorePage& Page);
}; // Size: 0x520

class APlayerStateRemnant : public APlayerStateGunfire
{
    FPlayerStateRemnantOnLocalPlayerTargetChanged OnLocalPlayerTargetChanged;         // 0x0408 (size: 0x10)
    void LocalPlayerTargetChanged();
    FPlayerStateRemnantOnCrossplayPlatformReplicated OnCrossplayPlatformReplicated;   // 0x0418 (size: 0x10)
    void OnReplicatedPlatformUpdate();
    uint8 CrossplayPlatform;                                                          // 0x0428 (size: 0x1)
    bool bTraveling;                                                                  // 0x0429 (size: 0x1)
    bool bIsLocalPlayerTarget;                                                        // 0x042A (size: 0x1)

    void SetIsLocalPlayerTarget(bool IsTarget);
    void OnRep_Traveling();
    void OnRep_CrossplayPlatform();
    bool IsTraveling();
}; // Size: 0x430

class APrismStone : public AEquipmentMod
{
    class UDataTable* PrismStoneTable;                                                // 0x0520 (size: 0x8)
    class UDataTable* MythicPrismStoneTable;                                          // 0x0528 (size: 0x8)
    int32 LevelUpRollsToChooseFrom;                                                   // 0x0530 (size: 0x4)
    int32 MaxSegments;                                                                // 0x0534 (size: 0x4)
    int32 MaxSegmentLevel;                                                            // 0x0538 (size: 0x4)
    int32 MythicMaxSegmentLevel;                                                      // 0x053C (size: 0x4)
    int32 BonusSegmentsWhenConditionsMet;                                             // 0x0540 (size: 0x4)
    class UConditionList* BonusSegmentsRequirementsToRoll;                            // 0x0548 (size: 0x8)
    class UConditionList* MythicSegmentsRequirementsToRoll;                           // 0x0550 (size: 0x8)
    float DefaultExpRequiredPerLevel;                                                 // 0x0558 (size: 0x4)
    float RequiredExperienceInc;                                                      // 0x055C (size: 0x4)
    float RequiredExperienceExp;                                                      // 0x0560 (size: 0x4)
    int32 RequiredExperienceRound;                                                    // 0x0564 (size: 0x4)
    float MythicExpRequired;                                                          // 0x0568 (size: 0x4)
    class UCurveFloat* ExperienceCurve;                                               // 0x0570 (size: 0x8)
    int32 MaxLevelForNormalizedCurve;                                                 // 0x0578 (size: 0x4)
    bool ExperienceCurveIsNormalized;                                                 // 0x057C (size: 0x1)
    float FinalExpCurveRequired;                                                      // 0x0580 (size: 0x4)
    float FeedDefaultExpGiven;                                                        // 0x0584 (size: 0x4)
    float FeedExperienceInc;                                                          // 0x0588 (size: 0x4)
    float FeedExperienceExp;                                                          // 0x058C (size: 0x4)
    int32 FeedExperienceRound;                                                        // 0x0590 (size: 0x4)
    class UCurveFloat* FeedWeightCurve;                                               // 0x0598 (size: 0x8)
    int32 FeedMaxLevel;                                                               // 0x05A0 (size: 0x4)
    class UCurveFloat* FeedExperienceCurve;                                           // 0x05A8 (size: 0x8)
    bool FeedExperienceCurveIsNormalized;                                             // 0x05B0 (size: 0x1)
    float FeedFinalCurveExpGiven;                                                     // 0x05B4 (size: 0x4)
    TArray<FItemQuantity> ItemsToConsumeOnFlush;                                      // 0x05B8 (size: 0x10)
    class UConditionList* StoneFeedConditions;                                        // 0x05C8 (size: 0x8)
    class UConditionList* PlayerFeedConditions;                                       // 0x05D0 (size: 0x8)
    class UConditionList* StoneFlushConditions;                                       // 0x05E0 (size: 0x8)
    class UConditionList* PlayerFlushConditions;                                      // 0x05E8 (size: 0x8)
    class UConditionList* StoneRemoveSegmentsConditions;                              // 0x05F0 (size: 0x8)
    class UConditionList* StoneRemoveMythicSegmentsConditions;                        // 0x05F8 (size: 0x8)
    class UConditionList* PlayerRemoveSegmentsConditions;                             // 0x0600 (size: 0x8)
    class UConditionList* StoneComboBypassConditions;                                 // 0x0608 (size: 0x8)
    class UConditionList* PlayerComboBypassConditions;                                // 0x0610 (size: 0x8)
    class UStatInfoSet* InspectStats;                                                 // 0x0618 (size: 0x8)

    void UIAddSegmentToPrismByNameID(FName NameID);
    void ServerSetHasRolled(bool Rolled);
    void ServerGenerateStartSeed();
    void ServerFlushSegment(int32 SegmentIndex, int32 NumRefundLevels);
    void ServerFlushPrismStone(bool RemoveSegments, bool RemovePendingExp, bool RemoveFeedData, bool RemoveStoredLevels);
    void ServerFeedGemData(FName FeedNameID, int32 GemLevelFed);
    void ServerAddSegmentToPrismByNameID(FName NameID, int32 ModifiedSeed);
    void PostComputePrismStats();
    void OnSegmentActionLoaded(FName SegmentNameID);
    void OnExperience(int32 Experience);
    void ModifyIncomingExperience(int32& Experience);
    bool IsMythicSegmentByNameID(FName NameID);
    bool IsComboSegmentByNameID(FName NameID);
    void InvalidateCharacterStats();
    bool HasSegmentWithNameID(FName NameID);
    bool HasMythicSegment();
    bool HasEmptySlots();
    bool HasBeenFed();
    int32 GetSegmentRarityByNameID(FName NameID);
    int32 GetSegmentMaxLevelByNameID(FName NameID);
    bool GetSegmentLevelByNameID(FName NameID, int32& OutLevel);
    EPrismSegmentCategory GetSegmentCategoryByNameID(FName NameID);
    float GetProgressToNextLevel();
    float GetProgressToNextExperienceLevel();
    int32 GetPrismStoneLevel();
    int32 GetPrismStoneExperienceLevel();
    TArray<FPotentialRoll> GetPossibleRollsFor(class AActor* TargetActor);
    int32 GetNumSegments();
    int32 GetNumEmptySlots();
    FName GetNameIDForSegment(int32 SegmentIndex);
    FName GetNameIDForObject(TSoftObjectPtr<UObject> SoftObject);
    int32 GetMaxPossibleSegments();
    float GetMaxFeedBonus();
    float GetLeftOverExperience();
    FInspectInfo GetInspectInfoFromNameID(FName NameID, int32 InspectLevel);
    float GetFeedBonusForNameID(FName NameID);
    float GetFeedBonusForFeedLevel(int32 FeedLevel);
    float GetFeedBonusAsRatioOfMaxForNameID(FName NameID);
    float GetFeedBonusAsPercentForNameID(FName NameID, class AActor* TargetActor);
    float GetExperienceRequiredForLevel(int32 TargetLevel);
    float GetExperienceGainFromFeedLevel(int32 GemLevelFed);
    class UObject* GetDataObjectForNameID(FName NameID);
    int32 GetCurrentMaxSegments();
    TArray<class UObject*> GetAllSegmentDataObjects();
    TArray<FFeedRatios> GetAllFeedBonusAsRatioOfMax(class AActor* TargetActor);
    TArray<FName> DetermineLevelUpRolls(class AActor* TargetActor);
    bool ConsumeExperienceForLevel(int32 TargetLevel);
    void ComputePrismStats();
    bool CanRoll();
    bool CanRemoveSegments();
    bool CanRemoveMythicSegments();
    bool CanFlushStone();
    bool CanBeFed(bool CheckForPendingRoll);
    void AddExperience(float Experience);
}; // Size: 0x620

class AQuestTrigger : public AActor
{
    class ATriggerVolume* TriggerVolume;                                              // 0x0290 (size: 0x8)
    FName NameID;                                                                     // 0x0298 (size: 0x8)
    FQuestTriggerOnPlayerEnter OnPlayerEnter;                                         // 0x02A0 (size: 0x10)
    void QuestTriggerPlayerDelegate(class ARemnantCharacter* Player);
    FQuestTriggerOnPlayerExit OnPlayerExit;                                           // 0x02B0 (size: 0x10)
    void QuestTriggerPlayerDelegate(class ARemnantCharacter* Player);
    bool bUseManualCollision;                                                         // 0x02C0 (size: 0x1)
    TArray<class ARemnantCharacter*> Characters;                                      // 0x02C8 (size: 0x10)

    bool IsLocalPlayerInRegion();
    class ATriggerVolume* GetTriggerVolume();
    TArray<class ARemnantCharacter*> GetCharacters();
    void EvaluateOverlaps();
}; // Size: 0x2D8

class ARemnantBeamWeapon : public ARemnantRangedWeapon
{
    bool BeamWeaponFiring;                                                            // 0x0E08 (size: 0x1)

    void SetBeamFiring_Server(bool Firing);
    void OnRep_BeamFiring();
    void OnEndBeamFX();
    void OnBeginBeamFX();
    bool IsBeamFiring();
}; // Size: 0xE10

class ARemnantCharacter : public APlayerGunfire
{
    class UActorCustomizationComponent* Customization;                                // 0x0B40 (size: 0x8)
    class URemnantPlayerInventoryComponent* Inventory;                                // 0x0B48 (size: 0x8)
    class UEmotesComponent* Emotes;                                                   // 0x0B50 (size: 0x8)
    TSubclassOf<class UAnimInstance> FemaleAnimInstanceClass;                         // 0x0B58 (size: 0x8)
    class USkeletalMesh* FemaleSkeletalMesh;                                          // 0x0B60 (size: 0x8)
    class UActorCustomizationSet* FemaleCustomizationSet;                             // 0x0B68 (size: 0x8)
    EGender Gender;                                                                   // 0x0B70 (size: 0x1)
    FRemnantCharacterOnPossessedBy OnPossessedBy;                                     // 0x0B78 (size: 0x10)
    void OnPossessedBy(class AController* NewController);
    bool bHasAggro;                                                                   // 0x0B88 (size: 0x1)
    bool bHasCloseAggro;                                                              // 0x0B89 (size: 0x1)
    TArray<class ACharacterGunfire*> ProxyAggroCharacters;                            // 0x0B90 (size: 0x10)
    int32 ControllerIndex;                                                            // 0x0BA0 (size: 0x4)
    int32 LastUsedItemId;                                                             // 0x0BA4 (size: 0x4)
    FString CurrentPlayerInfoTag;                                                     // 0x0BA8 (size: 0x10)
    FString CurrentPlayerGenderTag;                                                   // 0x0BB8 (size: 0x10)
    bool ShowHelmet;                                                                  // 0x0BCA (size: 0x1)
    FName HelmetSlot;                                                                 // 0x0BCC (size: 0x8)
    FName ShowHelmetOption;                                                           // 0x0BD4 (size: 0x8)
    class ACheckpoint* GrabbedCheckpoint;                                             // 0x0BF0 (size: 0x8)
    TSubclassOf<class UItemType> PrimaryWeaponType;                                   // 0x0BF8 (size: 0x8)
    float ObstructedAdditionalDistance;                                               // 0x0C00 (size: 0x4)
    float ObstructedAdditionalRadius;                                                 // 0x0C04 (size: 0x4)
    FGunObstructionParameters StandingParameters;                                     // 0x0C08 (size: 0xA0)
    FGunObstructionParameters StandingExtentParameters;                               // 0x0CA8 (size: 0xA0)
    FGunObstructionParameters CrouchingParameters;                                    // 0x0D48 (size: 0xA0)
    FGunObstructionParameters CrouchExtentParameters;                                 // 0x0DE8 (size: 0xA0)
    FRemnantCharacterOnAimChange OnAimChange;                                         // 0x0E88 (size: 0x10)
    void OnAimEvent(class AActor* Character, bool IsAiming);
    FRemnantCharacterOnAggroChanged OnAggroChanged;                                   // 0x0E98 (size: 0x10)
    void OnAggroEvent();
    bool bDeactivated;                                                                // 0x0EA8 (size: 0x1)
    TArray<FPersistentBuff> PersistentBuffs;                                          // 0x0EB0 (size: 0x10)
    bool bOnlyExitDialogFromHostileDamage;                                            // 0x0EC0 (size: 0x1)
    bool bManualIgnoreDamageExitingDialog;                                            // 0x0EC1 (size: 0x1)
    TArray<class TSubclassOf<UDamageClass>> ExitDialogDamageClasses;                  // 0x0EC8 (size: 0x10)

    void UpdatePlayerInfoTags();
    void UpdatePersistentBuffs();
    void TeleportToSpawnPoint(class AActor* SpawnPoint);
    void SetSpawnPoint(class ASpawnPoint* SpawnPoint);
    void SetHelmetShown(bool bShow);
    void SetGrabbedCheckpoint(class ACheckpoint* NewCheckpoint);
    void SetDeactivated();
    void ServerSetHelmetShown(bool bShow);
    void ResetAmmoInClip();
    int32 RequestPowerLevel();
    int32 RequestArchetypeLevel();
    void RemovePersistentBuff(const class UActionBuff* Buff);
    void RemoveAggroProxyCharacter(class ACharacterGunfire* Character);
    void OnShowHelmetOptionChanged(class UUserSetting* AppliedSetting, class UGameUserSettingsGunfire* UserSettings);
    void OnRespawnAfterDeath();
    void OnRep_ShowHelmet();
    void OnRep_GrabbedCheckpoint(class ACheckpoint* Previous);
    void OnRep_Deactivated();
    void OnCharacterInventoryChanged();
    void OnCharacterDied(uint8 Reason, class ACharacterGunfire* Character, class AActor* Cause);
    void OnArchetypeRevoked();
    bool IsReviving();
    bool IsDead();
    void InitializePersistentBuffs();
    bool HasUnlockedSecondaryArchetype();
    float GetHealthClampMod();
    class ARangedWeapon* GetCurrentRangedWeapon();
    float GetClampedMaxHealth();
    class USavedCharacter* GetCharacterInfo();
    int32 GetAge();
    int32 ComputePowerLevel();
    int32 ComputeOffenseLevel();
    int32 ComputeItemLevel();
    int32 ComputeEquipmentLevel(FName Tag, int32 HighestItemLevelWeight);
    int32 ComputeDefenseLevel();
    int32 ComputeArchetypeLevel();
    void ClientTeleportToSpawnPoint(class ASpawnPoint* SpawnPoint);
    void ClientTeleport(FTransform Transform);
    void ClientSetSpawnPoint(const FPersistenceKey& SpawnPointID);
    void ClientRemoveAllPings();
    void BroadcastAimEvent(bool Aiming);
    void AddOrUpdatePersistentBuff(const class UActionBuff* Buff);
    void AddAggroProxyCharacter(class ACharacterGunfire* Character);
}; // Size: 0xEE0

class ARemnantGameMode : public AGameModeGunfire
{
    TSubclassOf<class ARemnantQuest> BaseQuest;                                       // 0x03D0 (size: 0x8)
    TSoftClassPtr<ARemnantQuest> IntroQuest;                                          // 0x03D8 (size: 0x30)
    TSubclassOf<class ARemnantQuest> AutoLoadQuest;                                   // 0x0408 (size: 0x8)
    TSubclassOf<class ARemnantQuest> DebugQuest;                                      // 0x0410 (size: 0x8)
    TSubclassOf<class AActor> DebugWaypointBP;                                        // 0x0418 (size: 0x8)
    bool DebugWithoutZone;                                                            // 0x0420 (size: 0x1)
    class URemnantQuestZone* DebugQuestStartZone;                                     // 0x0428 (size: 0x8)
    class URemnantQuestZoneLink* DebugQuestStartWaypoint;                             // 0x0430 (size: 0x8)
    FRemnantGameModeEventOnDebugQuestLoading EventOnDebugQuestLoading;                // 0x0440 (size: 0x10)
    void OnDebugQuestLoading(bool IsLoading);
    class ARemnantQuest* PendingDebugQuestInstance;                                   // 0x0458 (size: 0x8)
    class ARemnantQuest* DebugQuestInstance;                                          // 0x0460 (size: 0x8)
    FRemnantGameModeOnAllPlayersDeadPreTryRespawn OnAllPlayersDeadPreTryRespawn;      // 0x0468 (size: 0x10)
    void OnAllPlayersDeadDelegate();
    FRemnantGameModeOnAllPlayersDead OnAllPlayersDead;                                // 0x0478 (size: 0x10)
    void OnAllPlayersDeadDelegate();
    FRemnantGameModeOnFinishRespawnAllPlayers OnFinishRespawnAllPlayers;              // 0x0488 (size: 0x10)
    void OnAllPlayersDeadDelegate();
    float FailResetDelay;                                                             // 0x0498 (size: 0x4)
    float MaxFailResetDelay;                                                          // 0x049C (size: 0x4)
    float ZoneTravelDelay;                                                            // 0x04A0 (size: 0x4)
    FRemnantGameModeOnWorldReset OnWorldReset;                                        // 0x04A8 (size: 0x10)
    void WorldResetDelegate();
    FRemnantGameModeOnWorldResetComplete OnWorldResetComplete;                        // 0x04B8 (size: 0x10)
    void WorldResetDelegate();
    FRemnantGameModeOnTravelCountdownComplete OnTravelCountdownComplete;              // 0x04F0 (size: 0x10)
    void TravelCountdownCompleteDelegate(FName Context, int32 ZoneID, FName LinkAddress);
    FTimerHandle RespawnHandle;                                                       // 0x0500 (size: 0x8)
    FTimerHandle FailsafeRespawnHandle;                                               // 0x0508 (size: 0x8)
    FTimerHandle PostDeathRespawnHandle;                                              // 0x0510 (size: 0x8)
    TArray<class ARemnantPlayerController*> WorldResetPlayers;                        // 0x0520 (size: 0x10)

    void TryRespawnPlayersPostDeath();
    void TravelToZone(FName Context, int32 DestZoneID, const FName& DestLink, class AActor* Source, bool bForce, bool bInstant);
    void TravelToLastCheckpoint(FName Context, class AActor* Source);
    void SetPostDeathScreenTime(float Time);
    void SetChunkDownloaded(FString PakPath);
    bool SetAsRootCheckpoint(const FZoneLinkInfo& NewZoneLink, bool IgnoreActive);
    bool SetAsRespawnZoneLink(const FZoneLinkInfo& NewZoneLink, bool bIgnoreWorldState);
    void RespawnDeadPlayersNearLivingPlayers(float RetryDelay);
    void OnStateDebugQuestLoaded(class AQuest* Quest);
    void OnSpawnDebugQuestLoaded(class AQuest* Quest);
    void OnFullGameAvailable();
    bool IsIntroQuestDisabled(const class UObject* WorldContextObject);
    bool IsIntroQuestComplete(const class UObject* WorldContextObject);
    bool IsEveryoneEntitled(TSubclassOf<class UEntitlementType> RequiredEntitlement, bool ShowFailDialog, bool KickUnentitled);
    void IncrementAllPlayersBossCounters();
    FZoneLinkInfo GetRespawnZoneLink();
    void ActivateCheckpoint(class ACheckpoint* Checkpoint);
}; // Size: 0x538

class ARemnantGameState : public AGameStateGunfire
{
    bool bTestMap;                                                                    // 0x03B8 (size: 0x1)
    float TravelCountdownAdditionalDistance;                                          // 0x03C0 (size: 0x4)
    class URemnantPingManager* PingManager;                                           // 0x03C8 (size: 0x8)
    TSubclassOf<class URemnantPingManager> PingManagerType;                           // 0x03D0 (size: 0x8)
    FRemnantGameStateOnZoneTravelStateChanged OnZoneTravelStateChanged;               // 0x03D8 (size: 0x10)
    void OnZoneTravelStateChanged(FZoneTravelState ZoneTravelState);
    FRemnantGameStateOnAllPlayersFinishedTravel OnAllPlayersFinishedTravel;           // 0x03E8 (size: 0x10)
    void FinishTravelEvent();
    FRemnantGameStateOnClientJoinBeginSpectate OnClientJoinBeginSpectate;             // 0x03F8 (size: 0x10)
    void OnClientJoinBeginSpectate(class APlayerState* Player);
    FZoneTravelState ZoneTravelState;                                                 // 0x0408 (size: 0x18)
    class ACheckpoint* ActivatedCheckpoint;                                           // 0x0420 (size: 0x8)
    class ACheckpoint* DeactivatingCheckpoint;                                        // 0x0428 (size: 0x8)
    class UTwitchIntegrationManager* TwitchIntegrationManager;                        // 0x0430 (size: 0x8)
    class ACheckpoint* PreviouslyActivatingCheckpoint;                                // 0x0440 (size: 0x8)
    class AActor* TravelCountdownSource;                                              // 0x0448 (size: 0x8)

    void OnRep_ZoneTravelState();
    void OnRep_ActivatedCheckpoint();
    void NotifyClientJoinBeginSpectate(class APlayerState* Player);
    void LogStats();
    bool IsZoneTravelPending(const class UObject* WorldContextObject, float& OutTimeRemaining);
    bool IsZoneTravelAvailable(const class UObject* WorldContextObject, EZoneTravelLock& OutReason, class AActor* Source, bool bIsTravelMenu, float AdditionalDistance);
    bool IsTravelPending(float& OutTimeRemaining);
    bool IsTravelAvailable(EZoneTravelLock& OutReason, class AActor* Source, bool bIsTravelMenu, float AdditionalDistance);
    class ACheckpoint* GetActivatedCheckpoint(const class UObject* WorldContextObject, bool bIncludeDeactivatingCheckpoint);
}; // Size: 0x450

class ARemnantHUD : public AUIHud
{
    class AActor* ContextActor;                                                       // 0x0418 (size: 0x8)

    class AUIActor* ShowUtilityRadial();
    void ShowLoading(bool Show);
    class AUIActor* ShowJoinSpectateScreen();
    class AUIActor* ShowInGameMenu();
    class AUIActor* ShowDeathScreen();
    class AUIActor* ShowConsumableRadial();
    class AUIActor* ShowCinematicMenu(class UObject* Cinematic, const TArray<class APlayerGunfire*>& RelevantPlayers, class AActor* MenuInstigator);
    bool ShouldShowSubtitles();
    bool ShouldShowHealthBars();
    void RemoveCheckpointNotification(FName NameID);
    void QueueNotification(ENotificationType Type, TSubclassOf<class UTrait> Trait, const FText& Text, const FText& Prompt, TSubclassOf<class AItem> ItemBP, int32 Value);
    void OnStopPendingTravel();
    void OnStartPendingTravel();
    bool IsLoadingScreenFinishedTransitioning();
    bool IsCheckpointNotificationActive(FName NameID);
    bool HasInvalidDialog();
    class UWidget* GetHudWidget();
    void FadeOut();
    void FadeIn();
    void FadeAudioOut(FName Reason, bool Instant, bool FadeAudio);
    void FadeAudioIn(FName Reason);
    void EnteringZoneAnimation(const FText& ZoneName);
    void ClearAllCheckpointNotifications();
    void AddCheckpointNotification(FName NameID, float TimeOverride);
}; // Size: 0x420

class ARemnantMeleeWeapon : public AMeleeWeapon
{
    class UWeaponAffinityComponent* WeaponAffinity;                                   // 0x06B8 (size: 0x8)
    TSubclassOf<class UDamageTypeGunfire> OverridePower2DamageType;                   // 0x06C0 (size: 0x8)

}; // Size: 0x6C8

class ARemnantPingActor : public AActor
{

    void SetPingDetails(float Duration, class UTexture2D* Icon, FColor Color, ETailType Tail, const FActionPing PingDetails);
    void OnCinematicEvent(class APlayerControllerGunfire* PlayerController, bool bIsInCinematic);
}; // Size: 0x290

class ARemnantPlayerController : public APlayerControllerGunfire
{
    FRemnantPlayerControllerOnSetPawn OnSetPawn;                                      // 0x08A8 (size: 0x10)
    void OnSetPawnEvent(class APawn* NewPawn, class APawn* PreviousPawn);
    FRemnantPlayerControllerOnPawnChanged OnPawnChanged;                              // 0x08B8 (size: 0x10)
    void OnPawnChangedEvent();
    FRemnantPlayerControllerOnSpawnLocationQueryEvent OnSpawnLocationQueryEvent;      // 0x08C8 (size: 0x10)
    void OnFindingSpawnLocationEvent(bool IsFindingStartLocation);
    FRemnantPlayerControllerOnNotifyQuestReward OnNotifyQuestReward;                  // 0x08D8 (size: 0x10)
    void QuestRewardDelegate(FRemnantQuestReward Reward);
    FRemnantPlayerControllerOnFinishTravelEvent OnFinishTravelEvent;                  // 0x08E8 (size: 0x10)
    void TravelCompleteDelegate();
    FRemnantPlayerControllerOnBeginTravelEvent OnBeginTravelEvent;                    // 0x08F8 (size: 0x10)
    void TravelCompleteDelegate();
    FRemnantPlayerControllerOnClientReadyForTravel OnClientReadyForTravel;            // 0x0908 (size: 0x10)
    void TravelCompleteDelegate();
    TSubclassOf<class UActionBase> TravelAction;                                      // 0x0918 (size: 0x8)
    int32 LevelsOnDuplicateTrait;                                                     // 0x0920 (size: 0x4)
    bool bKeepPawnWhenTraveling;                                                      // 0x0924 (size: 0x1)
    float TravelCleanupDelay;                                                         // 0x0928 (size: 0x4)
    TSoftClassPtr<ARemnantQuest> IntroQuest;                                          // 0x0930 (size: 0x30)
    FName IntroQuestStartLink;                                                        // 0x0960 (size: 0x8)
    FRemnantPlayerControllerOnLocalPlayerFinishedLevelSequence OnLocalPlayerFinishedLevelSequence; // 0x0968 (size: 0x10)
    void OnLocalPlayerFinishedLevelSequence(class AController* Controller, FCinematicPlayerSettings CinematicSettings, class ULevelSequence* CurrentSequence, class AActor* SequenceInstigator);
    bool bPrimaryWeaponToggled;                                                       // 0x097A (size: 0x1)
    uint8 CrossplayPlatform;                                                          // 0x097B (size: 0x1)
    FRemnantPlayerControllerOnPingFailed OnPingFailed;                                // 0x0980 (size: 0x10)
    void OnPingFailedEvent(class AController* Controller, EPingGenerationResult Result);
    FTimerHandle FinishTravelHandle;                                                  // 0x0A50 (size: 0x8)
    FRemnantPlayerControllerOnRespawnedAtHostEvent OnRespawnedAtHostEvent;            // 0x0A70 (size: 0x10)
    void CustomRespawnEvent();
    FRemnantPlayerControllerOnTriedRespawnWhileAliveEvent OnTriedRespawnWhileAliveEvent; // 0x0A80 (size: 0x10)
    void CustomRespawnEvent();
    FRemnantPlayerControllerOnDeathScreenUnlocked OnDeathScreenUnlocked;              // 0x0A90 (size: 0x10)
    void OnDeathLockEvent();
    FRemnantPlayerControllerOnPendingPlayStateActive OnPendingPlayStateActive;        // 0x0AA0 (size: 0x10)
    void OnPendingPlayStateActive(class AController* Controller, FName StateName);
    class URemnantArchetype* CachedArchetype;                                         // 0x0AB8 (size: 0x8)
    class URemnantArchetype* CachedSecondaryArchetype;                                // 0x0AC0 (size: 0x8)
    EPlayerTravelState TravelState;                                                   // 0x0C70 (size: 0x1)
    TArray<FRemnantQuestReward> QueuedQuestRewards;                                   // 0x0CB0 (size: 0x10)
    TArray<FRemnantQuestReward> QueuedNotifyQueue;                                    // 0x0CC0 (size: 0x10)
    EMusicState MusicState;                                                           // 0x0CD1 (size: 0x1)
    bool Respawning;                                                                  // 0x0CD2 (size: 0x1)
    bool bSupportsSpawnAtHost;                                                        // 0x0CD4 (size: 0x1)
    FEQSParametrizedQueryExecutionRequest SpawnHostQuery;                             // 0x0CD8 (size: 0x48)
    TArray<FName> InvalidPlatformTags;                                                // 0x0D20 (size: 0x10)
    TArray<class AEventRegion*> EventRegions;                                         // 0x0DB0 (size: 0x10)
    TSubclassOf<class UUserWidget> DeathScreenContextOverride;                        // 0x0DD0 (size: 0x8)
    FName LoadingState;                                                               // 0x0DDC (size: 0x8)
    FName PendingTravelState;                                                         // 0x0DE4 (size: 0x8)
    FName CinematicState;                                                             // 0x0DEC (size: 0x8)
    FName FinalizeResetState;                                                         // 0x0DF4 (size: 0x8)
    FName AliveResetState;                                                            // 0x0DFC (size: 0x8)
    FName RespawnedResetState;                                                        // 0x0E04 (size: 0x8)
    FName DeadResetState;                                                             // 0x0E0C (size: 0x8)
    FName SpectatingState;                                                            // 0x0E14 (size: 0x8)
    FName DyingState;                                                                 // 0x0E1C (size: 0x8)
    FName JoiningState;                                                               // 0x0E24 (size: 0x8)
    FName CinematicFromWorldReset;                                                    // 0x0E2C (size: 0x8)
    float AudioListenerPlayerCamLerp;                                                 // 0x0E40 (size: 0x4)
    float AudioListenerPlayerOffset;                                                  // 0x0E44 (size: 0x4)
    TArray<FName> TeleportStates;                                                     // 0x0E48 (size: 0x10)
    class APawn* DeadPawn;                                                            // 0x0E58 (size: 0x8)
    class APawn* CachedPawn;                                                          // 0x0E60 (size: 0x8)
    TArray<int32> PendingRewards;                                                     // 0x0EC0 (size: 0x10)
    TArray<int32> PendingCurrencyRewards;                                             // 0x0ED0 (size: 0x10)
    FRemnantPlayerControllerOnLicensesGiven OnLicensesGiven;                          // 0x0EE8 (size: 0x10)
    void OnGivenLicensesEvent(class AController* Controller);

    void UpdatePlayState();
    EPlayerTravelResult TravelPlayerTo(FName Context, int32 DestZoneID, const FName& DestLink, bool bForce, bool bInstant);
    void SwapCharacter(const FZoneLinkInfo& StartingWaypoint);
    void StreamActiveCharacterToServer();
    void ShowTutorial(TSubclassOf<class URemnantTutorial> Tutorial, class AActor* ContextActor);
    void ShowGameModeScreen(TSubclassOf<class AUIActor> Dialog);
    void SetReadyToTravel();
    void SetIntroComplete();
    void SetEntitlementLock(bool Locked);
    void SetDeathScreenLock(bool Locked);
    void SetDeathScreenContextClass(TSubclassOf<class UUserWidget> ContextOverride);
    void ServerWorldResetComplete();
    void ServerUpdateUsingMultiplayerFeatures();
    void ServerUpdateLicensedContent(const TArray<FString>& Licenses);
    void ServerUnlockItemAward(TSubclassOf<class UItemAward> ItemAward, bool bDoNotify, bool bAutoEquip);
    void ServerUnlockArchetypeAward(TSubclassOf<class UArchetypeAward> ArchetypeAward, bool bDoNotify);
    void ServerUnlockAccountCurrency(TSubclassOf<class AItem> CurrencyType, int32 Quantity, bool bDoNotify);
    void ServerStreamCharacterFinalize();
    void ServerStreamCharacterChunk(const TArray<uint8>& Chunk);
    void ServerStreamCharacterBegin(int32 DataSize, int32 DataSize_Compressed);
    void ServerSetCurrentLock(EZoneTravelLock NewLock, bool bNewIsSaving, bool bNewWantsTravelMenuAccess);
    void ServerSetCrossplayPlatform(uint8 ClientCrossplayPlatform);
    void ServerSetArchetype(FString NameOfBP, int32 ArchetypeLevel, int32 GearLevel, int32 Slot);
    void ServerRevokeItemAward(TSubclassOf<class UItemAward> ItemAward);
    void ServerRespawnSwappedCharacter(int32 ZoneID, FName ZoneNameId);
    void ServerRemoveTravelState();
    void ServerRemoveItem(FString NameOfBP, int32 Quantity);
    void ServerReliableCameraLocationUpdate(FVector_NetQuantize CamLoc);
    void ServerReadyToTravel();
    void ServerReadyForWorldReset();
    void ServerOnDataSynchronized();
    void ServerNotifyPendingPlayStateActive(FName PendingPlayState);
    void ServerInspectableUp(class AActor* Inspectable);
    void ServerInspectableToggle(class AActor* Inspectable);
    void ServerInspectablePrev(class AActor* Inspectable);
    void ServerInspectableOpen(class AActor* Inspectable);
    void ServerInspectableNext(class AActor* Inspectable);
    void ServerInspectableDown(class AActor* Inspectable);
    void ServerHandleSkipIntro();
    void ServerGiveItemSilent(FString NameOfBP, int32 Quantity, int32 LevelOverride, bool bAutoEquip);
    void ServerGiveItem(FString NameOfBP, int32 Quantity, int32 LevelOverride, bool bAutoEquip);
    void ServerEndInspect(class AActor* Inspectable);
    void ServerDestinationZoneLoaded();
    void ServerClearWaitingForZones(int32 SyncCounter);
    void ServerBeginInspect(class AActor* Inspectable);
    void ServerAddExperience(class UProgressionComponent* Progression, int32 Amount);
    void Respawn(const FZoneLinkInfo& StartingWaypoint);
    void RemoveAccountAwardListener(const FRemoveAccountAwardListenerEvent& Event);
    void RefreshAccountAwards();
    void QueueManualQuestReward(class ARemnantQuest* Quest, const TArray<TSoftClassPtr<AItem>>& Items, bool bSkipDuplicates, bool bAutoEquip, ERemnantQuestRewardType RewardType, int32 Quantity, int32 LevelOverride, bool bIsArchetype, bool bWantsSaveOnAward);
    void OnStopFindingSpawnLocation();
    void OnStartFindingSpawnLocation();
    void OnSessionDisconnected(class UWorld* InWorld, class UNetDriver* NetDriver);
    void OnServerFinalizeTravel();
    void OnRootQuestLoaded(class AQuest* Quest);
    void OnRootQuestFailedToLoad(class AQuest* Quest);
    void OnReadyToTravel(int32 PendingZoneID);
    void OnPlayStateChanged(FName PreviousState, FName NewState);
    void OnPlayInEditor();
    void OnPlayerDied(uint8 Reason, class ACharacterGunfire* DeadCharacter, class AActor* Cause);
    void OnFinishWorldReset(class ACheckpoint* ActivatedCheckpoint);
    void OnFinishTravelLoad();
    void OnFinishTravel();
    void OnFinishPlayStateTransition(FName NewState);
    void OnEntitlementsChanged();
    void OnDeceased();
    void OnBeginWorldReset(class ACheckpoint* ActivatedCheckpoint, bool bWasDead);
    void OnBeginTravel(int32 PendingZoneID);
    void OnAllZonesUnloaded();
    void MarkRevived();
    bool IsPlayerDead();
    bool IsIntroQuestDisabled(const class UObject* WorldContextObject);
    bool IsIntroQuestComplete(const class UObject* WorldContextObject);
    bool IsDeathScreenLocked();
    bool IsAwardingArchetype();
    bool HasGivenLicenses();
    bool HasFinishedInitialJoin();
    bool HasAccountAward(TSubclassOf<class UAccountAward> Award);
    void HandleSkipIntro();
    void GiveTableRewards(class USpawnTable* SpawnTable, TArray<FName> SpawnTags, FRemnantQuestReward& Reward, int32 RandomSeed);
    void GiveQuestRewards(class ARemnantQuest* Quest, class USpawnTable* SpawnTable, TArray<FName> SpawnTags, ERemnantQuestRewardType RewardType, int32 RandomSeed);
    void GiveAccountAward(TSubclassOf<class UAccountAward> NewAward);
    float GetTimeSinceLastInput();
    bool GetTargetZoneLink(FZoneLinkInfo& OutZoneLink, bool bSkipTravelDestination);
    int32 GetScalingLevelOffset();
    class UInventoryComponent* GetRelevantInventoryComponentForItemType(TSubclassOf<class UItemType> ItemType);
    class UInventoryComponent* GetRelevantInventoryComponentForItem(TSubclassOf<class AItem> Item);
    class UTraitsComponent* GetPlayerTraits();
    class UInventoryComponent* GetPlayerInventory();
    bool GetIsAwaitingSpawnLocation();
    TSubclassOf<class UUserWidget> GetDeathScreenContextClass();
    class AZoneActor* GetCurrentZone();
    EZoneTravelLock GetCurrentTravelLock();
    class APawn* GetCurrentOrDeadPawn();
    TArray<TSoftClassPtr<AItem>> GetAdditionalItemsForAccountAward(TSubclassOf<class AItem> Item);
    EPingGenerationResult GatherPing(FActionPing& OutPing);
    void EnableWidgetComponentInteraction(bool bEnabled);
    int32 ComputePowerLevel();
    int32 ComputeItemLevel();
    void ClientUpdateUsingMultiplayerFeatures(bool bEnabled);
    void ClientUpdateFogOfWar(int32 ZoneID, const FVisitedCoordinates& VisitedCoordinatesMap);
    void ClientUpdateDeathScreenContextClass(TSubclassOf<class UUserWidget> ContextClass);
    void ClientUpdateAwaitingStartLocation(bool bIsFindingSpawnLocation);
    void ClientUpdateArchetype(TSubclassOf<class URemnantArchetype> Archetype, bool bSecondary);
    void ClientSetWaitingForZones(int32 SyncCounter);
    void ClientSetSpawnPrerequisites(FPlayerSpawnPrerequisites Prerequisites);
    void ClientSetMusicState(EMusicState State);
    void ClientRequestPendingPlayState(FName PendingPlayState);
    void ClientRequestCinematicFromWorldReset(bool Request);
    void ClientPrepareForTravel(bool bRespawning, FPlayerTravelContext TravelContext);
    void ClientOnSessionChanged();
    void ClientNotifySpawned();
    void ClientNotifyQuestReward(const FRemnantQuestReward& QuestReward);
    void ClientLoadDestinationZone();
    void ClientIncrementBossCounter();
    void ClientHandleDeceased(bool bExitToMenu);
    void ClientGiveAccountAward(TSubclassOf<class UAccountAward> NewAward);
    void ClientFinishWorldReset(class ACheckpoint* ActivatedCheckpoint);
    void ClientFinishTravel(FTransform Destination);
    void ClientBeginWorldReset(class ACheckpoint* ActivatedCheckpoint, bool bWasDead);
    void ClearTravelLock(EZoneTravelLock Lock);
    void ClearPawn(bool SetCurrentAsDead, bool ShouldClearDeadPawn);
    void ClearDeadPawn();
    void ClearCachedSecondaryArchetype();
    void ClearCachedArchetype();
    bool CanRespawnPlayers();
    void BroadcastPing(const FActionPing& PingRequest);
    void BroadcastFinishedLevelSequence(FCinematicPlayerSettings CinematicSettings, class UObject* CurrentCinematic, class AActor* SequenceInstigator);
    void BroadcastEmote(TSubclassOf<class UEmote> Emote);
    void BroadcastClientFinishedLevelSequence(FCinematicPlayerSettings CinematicSettings, class UObject* CurrentCinematic, class AActor* SequenceInstigator);
    void AwardArchetype(class URemnantArchetype* ArchetypeClass, class ARemnantQuest* Quest, ERemnantQuestRewardType RewardType, bool bUseWhitelist, TArray<class TSubclassOf<AItem>> WhitelistClasses, bool bAddTraits, bool bAutoEquipArchetype, bool bAutoEquipItems, bool bSecondaryArchetype);
    EPingGenerationResult AttemptPing();
    void ApplyTravelLock(EZoneTravelLock Lock);
    void AddAccountAwardListener(const FAddAccountAwardListenerEvent& Event);
}; // Size: 0xF10

class ARemnantQuest : public AQuest
{
    class UPersistenceComponent* PersistenceComponent;                                // 0x03B8 (size: 0x8)
    class UVariableComponent* VariableComponent;                                      // 0x03C0 (size: 0x8)
    ERemnantQuestType Type;                                                           // 0x03C8 (size: 0x1)
    ERemnantQuestRarity Rarity;                                                       // 0x03C9 (size: 0x1)
    int32 MaxUsageCount;                                                              // 0x03CC (size: 0x4)
    ERemnantQuestDebugState DebugState;                                               // 0x03D0 (size: 0x1)
    bool IsOneShot;                                                                   // 0x03D1 (size: 0x1)
    int32 ManualOrderID;                                                              // 0x03D4 (size: 0x4)
    bool IgnoreTileExclusivity;                                                       // 0x03D8 (size: 0x1)
    bool IgnoresTileIDRequirement;                                                    // 0x03D9 (size: 0x1)
    EQuestMode QuestGameMode;                                                         // 0x03DA (size: 0x1)
    TSubclassOf<class UAccountAward> RequiredAward;                                   // 0x03E0 (size: 0x8)
    TArray<class USpawnTable*> ResourceCachedSpawns;                                  // 0x03E8 (size: 0x10)
    TSoftObjectPtr<UWorld> Container;                                                 // 0x03F8 (size: 0x30)
    int32 LevelMin;                                                                   // 0x0428 (size: 0x4)
    int32 LevelMax;                                                                   // 0x042C (size: 0x4)
    TArray<FRemnantQuestBreadcrumb> Breadcrumbs;                                      // 0x0430 (size: 0x10)
    int32 Level;                                                                      // 0x0440 (size: 0x4)
    int32 Difficulty;                                                                 // 0x0444 (size: 0x4)
    FTimespan PlayTime;                                                               // 0x0448 (size: 0x8)
    int32 SlotID;                                                                     // 0x0450 (size: 0x4)
    int32 ZoneID;                                                                     // 0x0454 (size: 0x4)
    FString BiomeName;                                                                // 0x0458 (size: 0x10)
    TSubclassOf<class UEntitlementType> RequiredEntitlement;                          // 0x0468 (size: 0x8)
    bool bDisableMultiplayer;                                                         // 0x0470 (size: 0x1)
    class UDataTable* ItemValueTable;                                                 // 0x0478 (size: 0x8)
    FRemnantQuestOnCheckpointSet OnCheckpointSet;                                     // 0x0480 (size: 0x10)
    void QuestVoidDelegate();
    FRemnantQuestOnSetRespawn OnSetRespawn;                                           // 0x0490 (size: 0x10)
    void QuestZonelinkEvent(FZoneLinkInfo ZoneLink);
    FRemnantQuestOnPreZoneLoaded OnPreZoneLoaded;                                     // 0x04A0 (size: 0x10)
    void QuestVoidDelegate();
    FRemnantQuestOnQuestLoaded OnQuestLoaded;                                         // 0x04B0 (size: 0x10)
    void QuestVoidDelegate();
    FRemnantQuestOnUpdateBreadcrumbs OnUpdateBreadcrumbs;                             // 0x04C0 (size: 0x10)
    void QuestVoidDelegate();
    TArray<FRemnantQuestBreadcrumbInfo> BreadcrumbInfo;                               // 0x04D0 (size: 0x10)
    ERemnantQuestStatus ServerStatus;                                                 // 0x04E0 (size: 0x1)
    int32 LastCheckpointZoneID;                                                       // 0x04E4 (size: 0x4)
    FName LastCheckpointNameID;                                                       // 0x04E8 (size: 0x8)
    int32 RespawnZoneID;                                                              // 0x04F0 (size: 0x4)
    FName RespawnLinkNameID;                                                          // 0x04F4 (size: 0x8)
    class ULevelStreaming* ContainerLevel;                                            // 0x0500 (size: 0x8)
    bool Created;                                                                     // 0x0508 (size: 0x1)
    TMap<FString, int32> UsageCount;                                                  // 0x0518 (size: 0x50)

    bool ShowQuestBreadcrumbs();
    bool ShouldBreadcrumbForName(FName Objective);
    bool ShouldBreadcrumb(FZoneLinkInfo ZoneLink);
    void SetRespawn(const FZoneLinkInfo& Respawn);
    void SetLastCheckpoint(const FZoneLinkInfo& Checkpoint);
    void OnRep_Status();
    void OnRep_BreadcrumbInfo();
    void OnComponentAdded(class UQuestComponent* QuestComponent, int32 OptionalSeed);
    void MulticastUnloadContainerLevel(bool UpdateServerStatus);
    void MulticastSetCheckpoint();
    bool IsStaticQuest();
    bool IsRootQuest();
    bool IsLoadingOrLoaded();
    bool IsLoaded();
    bool IsChildQuest();
    bool HasRootQuestSlotID();
    bool HasRespawn();
    bool HasQuestEntitlements();
    bool HasLastCheckpoint();
    bool HasFailed();
    bool HasBaseQuestSlotID();
    bool HasActiveBreadcrumbs();
    void GiveRewardToPlayerController(class ARemnantPlayerController* Player, class USpawnTable* SpawnTable, FName SpawnTag, TArray<FName> AdditionalTags, ERemnantQuestRewardType RewardType, int32 RandomSeed);
    void GiveRewardToPlayer(class ARemnantCharacter* Player, class USpawnTable* SpawnTable, FName SpawnTag, TArray<FName> AdditionalTags, ERemnantQuestRewardType RewardType);
    void GiveReward(class USpawnTable* SpawnTable, FName SpawnTag, TArray<FName> AdditionalTags, ERemnantQuestRewardType RewardType);
    void GiveDetailedRewardToPlayerController(class ARemnantPlayerController* Player, class USpawnTable* SpawnTable, FName SpawnTag, TArray<FName> AdditionalTags, FRemnantQuestReward& Reward, int32 RandomSeed);
    void GiveDetailedReward(class USpawnTable* SpawnTable, FName SpawnTag, TArray<FName> AdditionalTags, FRemnantQuestReward& Reward);
    FZoneLinkInfo GetRespawn();
    bool GetQuestZoneLabelOverride(FText& OutText);
    int32 GetQuestLevel();
    class UInventoryComponent* GetQuestInventory();
    void GetQuestEntitlements(TArray<class TSubclassOf<UEntitlementType>>& OutEntitlements, bool bGetMissingOnly);
    bool GetObjectQuestValue(UClass* ObjectBP, int32& ObjectValue, float& OutSellScalar, int32& OutPickupValue);
    FZoneLinkInfo GetLastCheckpoint();
    FString GetBiomeName();
    TArray<FZoneLinkInfo> GetAutoJoinZoneLinks();
    void EventSetRespawn(FZoneLinkInfo ZoneLink);
    void EventQuestComplete(class AQuest* Quest, EQuestResult Result);
    void EventAddItem(TSubclassOf<class AItem> ItemBP, int32 Quantity);
    void DeactivateQuest();
    void CompleteBreadcrumb(FName BreadcrumbNameID);
    void ActivateQuestItemEvents();
    ERemnantQuestStatus ActivateQuest();
}; // Size: 0x578

class ARemnantRangedWeapon : public ARangedWeapon
{
    TSubclassOf<class ARemnantWeaponMod> DefaultMod;                                  // 0x0CD8 (size: 0x8)
    class UWeaponAffinityComponent* WeaponAffinity;                                   // 0x0CE0 (size: 0x8)
    bool bResetAmmoOnEquip;                                                           // 0x0CE8 (size: 0x1)
    class UInputAction* AltFireInputAction;                                           // 0x0CF8 (size: 0x8)
    float Power;                                                                      // 0x0D00 (size: 0x4)
    uint8 Charges;                                                                    // 0x0D04 (size: 0x1)
    float PassiveModPowerRegenFrequency;                                              // 0x0D08 (size: 0x4)
    FRemnantRangedWeaponOnPowerChanged OnPowerChanged;                                // 0x0D10 (size: 0x10)
    void RangedWeaponPowerDelegate(float Power);
    FRemnantRangedWeaponOnChargesChanged OnChargesChanged;                            // 0x0D38 (size: 0x10)
    void RangedWeaponPowerDelegate(float Power);
    FRemnantRangedWeaponOnUseMod OnUseMod;                                            // 0x0D60 (size: 0x10)
    void RangedWeaponVoidDelegate();
    FRemnantRangedWeaponOnUseModFail OnUseModFail;                                    // 0x0D70 (size: 0x10)
    void RangedWeaponVoidDelegate();
    FRemnantRangedWeaponOnActivateMod OnActivateMod;                                  // 0x0D80 (size: 0x10)
    void RangedWeaponActiveDelegate(EModActiveState ActiveState);
    bool IgnoreWindUp;                                                                // 0x0D90 (size: 0x1)
    bool bModifyNonAimReticle;                                                        // 0x0D91 (size: 0x1)
    EModActiveState ActiveState;                                                      // 0x0D92 (size: 0x1)
    int32 ActiveModActionID;                                                          // 0x0D94 (size: 0x4)
    float AdditionalRadius;                                                           // 0x0DE8 (size: 0x4)
    float AdditionalDistance;                                                         // 0x0DEC (size: 0x4)
    FVector AdditionalRelativeOffsets;                                                // 0x0DF0 (size: 0x18)

    void UseMod();
    void UseCharges(int32 NumCharges);
    void UseCharge();
    void UseAllCharges();
    bool ShouldModCancelUse();
    void SetOverrideWeaponModeFromMod();
    void SetModActive(EModActiveState ModState, int32 ActionID, bool bForceNotify);
    void SetIgnoreWindUp(bool Ignore);
    void ServerUseWithAim(FVector_NetQuantize AimOrigin, FVector_NetQuantize AimEnd, bool bAltFireHeld);
    void ServerUseHeld();
    void ServerUse();
    void OnRep_Power();
    void OnRep_ModActive();
    void OnRep_Charges();
    void OnFinishWeaponModeAnimation();
    void OnFinishUseState(const FName& StateName, const FName& PreviousStateName);
    void OnFinishUseAnimation();
    void OnAltFireReleased();
    void OnAltFirePressed();
    void OnActivateSecondary();
    void OnActivate();
    void OnActionRemoved(class UActionBase* Action);
    void MulticastUse();
    bool IsModSecondaryUse();
    bool IsModActive();
    bool HasCharges();
    class ARemnantWeaponMod* GetWeaponMod();
    float GetPower();
    EModActiveState GetModActiveState();
    float GetModActiveRemainingPct();
    uint8 GetCharges();
    void EndUseAnimation();
    void DelayedDeactivate();
}; // Size: 0xE08

class ARemnantSpectatorPawn : public ASpectatorPawn
{
    class USpectatorTargetComponent* CurrentSpectatorTarget;                          // 0x0340 (size: 0x8)
    class AActor* PrevViewTarget;                                                     // 0x0348 (size: 0x8)

    void OnValidTarget();
    void OnTargetUnavailable(class USpectatorTargetComponent* SpectatorTarget);
    void OnSpectateTarget(class AActor* Target);
    void OnLeaveTarget();
    void OnInvalidTarget();
    void OnFinishTravel();
    bool IsValidTarget(class AActor* Target);
    int32 GetNumAvailableTargets();
    class AActor* GetCurrentTarget(bool bOnlyIfValid);
}; // Size: 0x350

class ARemnantUIActor : public AUIActor
{
    EDialogTravelLock TravelLock;                                                     // 0x0310 (size: 0x1)
    bool bAllowedDuringTravel;                                                        // 0x0311 (size: 0x1)
    bool bEnableControllerCursor;                                                     // 0x0312 (size: 0x1)

    void SetCursorStateOnInstance(ECursorOverrideState CursorActiveState);
    void DeviceChangedCallback(int32 ControllerId, EInputDevice CurrentInputDevice, EInputDevice NewInputDevice);
}; // Size: 0x318

class ARemnantWeaponMod : public AEquipmentMod
{
    float PowerBasis;                                                                 // 0x0530 (size: 0x4)
    uint8 MaxCharges;                                                                 // 0x0534 (size: 0x1)
    EModInputMode InputMode;                                                          // 0x0535 (size: 0x1)
    TArray<FName> PreviewAnimTags;                                                    // 0x0538 (size: 0x10)
    bool bStowWeaponForPreview;                                                       // 0x0548 (size: 0x1)
    float MinimumHoldTime;                                                            // 0x054C (size: 0x4)
    float MaximumHoldTime;                                                            // 0x0550 (size: 0x4)
    bool bShouldUseChargesDuringWeaponMode;                                           // 0x0554 (size: 0x1)
    bool bUseAllChargesOnConsume;                                                     // 0x0555 (size: 0x1)
    int32 NumChargesConsumedOnAllConsume;                                             // 0x0558 (size: 0x4)
    int32 NumChargesConsumedOnUse;                                                    // 0x055C (size: 0x4)
    bool WeaponModeHasInfiniteClip;                                                   // 0x0560 (size: 0x1)
    bool bToggleable;                                                                 // 0x0561 (size: 0x1)
    bool bHasSecondaryAction;                                                         // 0x0562 (size: 0x1)
    bool bAllowDeactivateIfNotSecondaryUse;                                           // 0x0563 (size: 0x1)
    bool bRequiresAllowActionForUse;                                                  // 0x0564 (size: 0x1)
    FName ModUsageTag;                                                                // 0x0568 (size: 0x8)
    bool bBlocksActionsWhileInUse;                                                    // 0x0570 (size: 0x1)
    bool AllowWeaponModeDuringAction;                                                 // 0x0571 (size: 0x1)
    bool AllowUseDuringWeaponUseDown;                                                 // 0x0572 (size: 0x1)
    bool NoModGenWhileModActive;                                                      // 0x0573 (size: 0x1)
    FRangedWeaponMode WeaponMode;                                                     // 0x0578 (size: 0x1A0)
    FName ActivateAnimation;                                                          // 0x0718 (size: 0x8)
    FName DeactivateAnimation;                                                        // 0x0720 (size: 0x8)
    bool SkipDeactivateAnimForLastCharge;                                             // 0x0728 (size: 0x1)
    FName ProjectileAssetToVisualize;                                                 // 0x072C (size: 0x8)
    FName UseStartAnimation;                                                          // 0x0734 (size: 0x8)
    FName UseAnimation;                                                               // 0x073C (size: 0x8)
    bool LoopUseAnimation;                                                            // 0x0744 (size: 0x1)
    FName UseEndAnimation;                                                            // 0x0748 (size: 0x8)
    FName SecondaryUseAnimation;                                                      // 0x0750 (size: 0x8)
    FName SecondaryHeldUseAnimation;                                                  // 0x0758 (size: 0x8)
    FName UseState;                                                                   // 0x0760 (size: 0x8)
    FName UseCrouchState;                                                             // 0x0768 (size: 0x8)
    bool bStowWeaponForUseAnimation;                                                  // 0x0770 (size: 0x1)
    FName ActiveVisual;                                                               // 0x0774 (size: 0x8)
    FName ActiveImpactEffectOverride;                                                 // 0x077C (size: 0x8)
    FName ActiveImpactEffectOverlayOverride;                                          // 0x0784 (size: 0x8)
    TArray<FName> CharacterAnimTags;                                                  // 0x0790 (size: 0x10)

    bool ShowReticule();
    void SetMinHoldTime(float HoldTime);
    void OnUse();
    void OnStartCustomIdle();
    void OnSecondaryActivate();
    void OnPreviewStart();
    void OnPreviewEnd();
    void OnPreFireEnd();
    void OnPreFireBegin();
    void OnPreActivate();
    void OnFireEnd();
    void OnFireBegin();
    void OnFire(const FVector& From, const FVector& To, float WeaponSpread);
    void OnEndUse();
    void OnEndCustomIdle();
    void OnDeactivate();
    void OnChargesChanged(int32 Charges);
    void OnCharacterHitTarget(const FDamageInfo& DamageInfo);
    void OnBeginUse();
    void OnActivate();
    void ModifyModPowerEx(class AActor* TargetActor, EEquipmentTarget EquipmentTarget, float Delta, FName TargetSlotNameID);
    void ModifyModPower(float Delta);
    void ModifyIsSecondaryUse(bool& bIsSecondaryUse);
    bool IsUseState(FName State);
    bool IsPreviewing();
    float GetWindupProgress(const float TimePassed);
    float GetWindupOverdrawnProgress(const float TimePassed);
    TArray<class ARemnantWeaponMod*> GetWeaponModsForModTarget(class AActor* TargetActor, EEquipmentTarget EquipmentTarget, FName TargetSlotNameID);
    class ARemnantRangedWeapon* GetWeapon();
    FName GetUseState();
    float GetPowerBasis();
    FName GetModDeactivateAnimation();
    float GetModActiveRemainingPct();
    FName GetModActivateAnimation();
    int32 GetMaxCharges();
    bool GetLastAltFireStateHeld();
    bool GetClientAimVector(FVector& AimOrigin, FVector& AimEnd);
    void DoInstantHit(const FVector& Origin, const FVector& End, float WeaponSpread);
    bool CanUse(bool IsSecondaryActivation);
    bool CanDeactivateMod();
    bool CanAddModPowerFromDamage(const FDamageInfo& DamageInfo);
    bool CalculateClientAimVector(FVector& AimOrigin, FVector& AimEnd);
    void ApplyDamageInfoToModPower(const FDamageInfo& DamageInfo, float ModPowerScalar, bool bForce, bool bIgnorePenalties, bool bFillActiveMods);
    void AddModPowerEx(FAddModPowerParams Params);
    void AddModPower(float Damage, float BonusModPowerMod, bool bFillActiveMods);
}; // Size: 0x7E0

class AUtilityItem : public AUseableItem
{
    uint8 MaxCharges;                                                                 // 0x07C8 (size: 0x1)
    float CooldownTime;                                                               // 0x07CC (size: 0x4)

    void UseCharge();
    void Recharge();
    uint8 GetCharges();
}; // Size: 0x7D0

class AZoneActor : public AActor
{
    class UMapGenComponent* MapGen;                                                   // 0x02A0 (size: 0x8)
    class UAIDirector* AIDirector;                                                    // 0x02A8 (size: 0x8)
    class UEncounterManager* EncounterManager;                                        // 0x02B0 (size: 0x8)
    class UAmbientSpawnManager* AmbientSpawnManager;                                  // 0x02B8 (size: 0x8)
    class UResourceSpawnManager* ResourceSpawnManager;                                // 0x02C0 (size: 0x8)
    class UPersistenceComponent* PersistenceComponent;                                // 0x02C8 (size: 0x8)
    int32 ID;                                                                         // 0x02D0 (size: 0x4)
    int32 Level;                                                                      // 0x02D4 (size: 0x4)
    int32 LevelMin;                                                                   // 0x02D8 (size: 0x4)
    int32 LevelMax;                                                                   // 0x02DC (size: 0x4)
    int32 ZoneLevel;                                                                  // 0x02E0 (size: 0x4)
    int32 ItemLevel;                                                                  // 0x02E4 (size: 0x4)
    int32 ParentZoneID;                                                               // 0x02E8 (size: 0x4)
    int32 QuestID;                                                                    // 0x02EC (size: 0x4)
    FName NameID;                                                                     // 0x02F0 (size: 0x8)
    FText Label;                                                                      // 0x02F8 (size: 0x18)
    int32 Seed;                                                                       // 0x0310 (size: 0x4)
    class UTileSet* TileSet;                                                          // 0x0318 (size: 0x8)
    TSoftObjectPtr<UWorld> MapTemplate;                                               // 0x0320 (size: 0x30)
    TSoftObjectPtr<UWorld> SkyBox;                                                    // 0x0350 (size: 0x30)
    TArray<FMapGenAttribute> Attributes;                                              // 0x0380 (size: 0x10)
    float DayLength;                                                                  // 0x0390 (size: 0x4)
    float DayOffset;                                                                  // 0x0394 (size: 0x4)
    bool Static;                                                                      // 0x0398 (size: 0x1)
    FVisitedCoordinates FowVisitedCoordinates;                                        // 0x03A0 (size: 0x38)
    FZoneActorOnPlayerEnteredZone OnPlayerEnteredZone;                                // 0x0410 (size: 0x10)
    void ZonePlayerDelegate(class APlayerController* Controller);
    FZoneActorOnPlayerExitedZone OnPlayerExitedZone;                                  // 0x0420 (size: 0x10)
    void ZonePlayerDelegate(class APlayerController* Controller);
    FZoneActorOnPreZoneLoaded OnPreZoneLoaded;                                        // 0x0430 (size: 0x10)
    void ZoneVoidDelegate();
    FZoneActorOnZoneLoaded OnZoneLoaded;                                              // 0x0440 (size: 0x10)
    void ZoneVoidDelegate();
    FZoneActorOnZoneUnloaded OnZoneUnloaded;                                          // 0x0450 (size: 0x10)
    void ZoneVoidDelegate();
    bool ZoneLevelInitialized;                                                        // 0x0460 (size: 0x1)
    TArray<FZoneLinkInfo> ZoneLinks;                                                  // 0x0468 (size: 0x10)
    TArray<FSoftObjectPath> DynamicResources;                                         // 0x0478 (size: 0x10)
    TArray<class UObject*> DynamicResourceRefs;                                       // 0x0488 (size: 0x10)
    TArray<class APlayerController*> Players;                                         // 0x04C0 (size: 0x10)
    FZoneState State;                                                                 // 0x04D0 (size: 0x60)
    FZoneState ServerState;                                                           // 0x0530 (size: 0x60)

    void UpdateLevelScaling(bool Force);
    void UnloadZone();
    void SetZoneLabel(FText NewLabel);
    void OnResourcesLoad();
    void OnRep_ServerState();
    void OnRep_Level();
    void OnMapGenInitialized();
    void OnMapGenFullyLoaded();
    void OnMapGenFailed();
    void OnFinalizeLoad();
    void LoadZone(FName Link);
    bool IsLoaded();
    bool IsFullyUnloaded();
    bool IsChildZone();
    bool HasFailedLoad();
    EZoneStatus GetZoneStatus();
    int32 GetZoneLevel();
    FString GetUniqueName();
    float GetTOD();
    class ARemnantQuest* GetQuest();
    class AZoneActor* GetParentZone();
    int32 GetItemLevel();
    bool ContainsActor(class AActor* Actor);
}; // Size: 0x5C8

class AZoneRegion : public AActor
{
    int32 Priority;                                                                   // 0x0290 (size: 0x4)
    FName RegionType;                                                                 // 0x0294 (size: 0x8)

    void OnRegionExit();
    void OnRegionEnter();
    bool Contains(const FVector& Location);
}; // Size: 0x2A0

class IFlashlightIlluminationInterface : public IInterface
{

    void OnFlashlightEndOverlap(class AActor* LightOwner);
    void OnFlashlightBeginOverlap(class AActor* LightOwner);
}; // Size: 0x28

class ILootSourceInterface : public IInterface
{

    void OverrideLootTable(class USpawnTable* SpawnTable, const TArray<FName>& SpawnTags);
}; // Size: 0x28

class IMinionInterface : public IInterface
{

    TArray<class UTexture2D*> GetStateIcons();
}; // Size: 0x28

class IMinionSummonableInterface : public IInterface
{

    int32 GetMaxSummons();
}; // Size: 0x28

class IQuestItemActionInterface : public IInterface
{

    FName GetTargetZoneID(class UObject* WorldContextObject);
    FName GetTargetActiveQuestID(class UObject* WorldContextObject);
    TSubclassOf<class UActionBase> GetGetActionToApply(class UObject* WorldContextObject);
}; // Size: 0x28

class IWorldResetInterface : public IInterface
{

    void OnWorldReset();
    void OnNotifyAllWorldReset();
}; // Size: 0x28

class UAITacticalGraphNodeVisualizerComponent : public UActorComponent
{
}; // Size: 0xA0

class UAITacticalPathCondition : public UCondition
{
    TSubclassOf<class UTacticalGraphQueryParams> Params;                              // 0x0030 (size: 0x8)

}; // Size: 0x38

class UAITacticalPathStateDecorator : public UActorStateDecorator
{
    TSubclassOf<class UTacticalGraphQueryParams> Params;                              // 0x0028 (size: 0x8)
    float AcceptanceRadius;                                                           // 0x0030 (size: 0x4)
    bool bUpdateTacticalPoint;                                                        // 0x0034 (size: 0x1)
    bool bNavigatePath;                                                               // 0x0035 (size: 0x1)
    FName BlackboardKey;                                                              // 0x0038 (size: 0x8)
    FName StatusKey;                                                                  // 0x0040 (size: 0x8)

}; // Size: 0x48

class UAITargetSwitchStateDecorator : public UActorStateDecorator
{
    ETargetSwitchType Type;                                                           // 0x0028 (size: 0x1)
    ETargetSelectionType SelectionType;                                               // 0x0029 (size: 0x1)
    FName EventRegionName;                                                            // 0x002C (size: 0x8)
    bool CooldownEnabled;                                                             // 0x0034 (size: 0x1)
    float CooldownMin;                                                                // 0x0038 (size: 0x4)
    float CooldownMax;                                                                // 0x003C (size: 0x4)

}; // Size: 0x40

class UAccountAward : public UObject
{
    FText Label;                                                                      // 0x0028 (size: 0x18)
    FText Description;                                                                // 0x0040 (size: 0x18)
    FText Requirement;                                                                // 0x0058 (size: 0x18)
    class UTexture2D* Image;                                                          // 0x0070 (size: 0x8)
    bool Silent;                                                                      // 0x0078 (size: 0x1)
    bool bAllowDuplicates;                                                            // 0x0079 (size: 0x1)
    bool bNotifyOnlyOnInitialAward;                                                   // 0x007A (size: 0x1)

}; // Size: 0x80

class UAccountAwardRecipe : public UCraftingRecipe_Base
{
    TSubclassOf<class UAccountAward> Award;                                           // 0x0150 (size: 0x8)

}; // Size: 0x158

class UActionBuff : public UActionBase
{
    float Duration;                                                                   // 0x03A8 (size: 0x4)
    bool Persistent;                                                                  // 0x03AC (size: 0x1)
    FName ContextualDialogTrigger;                                                    // 0x03B0 (size: 0x8)
    float ContextualDialogTriggerRate;                                                // 0x03B8 (size: 0x4)
    bool IgnoreOwnerTimeDilation;                                                     // 0x03BC (size: 0x1)
    int32 VisualPriority;                                                             // 0x03C0 (size: 0x4)
    float ElapsedTime;                                                                // 0x03C4 (size: 0x4)
    class UActorCustomizationComponent* CachedVisuals;                                // 0x03D0 (size: 0x8)
    class UActionComponent* CachedActions;                                            // 0x03D8 (size: 0x8)

    void SavePersistenceMetadata(TMap<FName, int32>& MetaData);
    void ResetTimerWithNewDuration(float InDuration);
    void ResetTimer();
    void PauseDuration(bool Paused);
    void OnAddedFromPersistence();
    void LoadPersistenceMetadata(const TMap<FName, int32>& MetaData);
    bool IsDurationPaused();
    float GetRemainingTime();
    float GetElapsedTimePct();
    bool GetDesiredVisual(FName& Slot, FName& ID);
    void ApplyTimerDelta(float DeltaTime);
}; // Size: 0x3E0

class UActionInfiniteStamina : public UActionBase
{
    float AIMaxDistance;                                                              // 0x03A8 (size: 0x4)
    float UpdateFrequency;                                                            // 0x03AC (size: 0x4)
    TArray<FName> OutOfCombatTags;                                                    // 0x03B0 (size: 0x10)
    bool bHasInfiniteStamina;                                                         // 0x03C0 (size: 0x1)

    void UpdateInfiniteStamina();
    void OnRep_HasInfiniteStamina();
}; // Size: 0x3D0

class UActionShield : public UActionBuff
{
    float ShieldMax;                                                                  // 0x03E0 (size: 0x4)
    float ShieldValue;                                                                // 0x03E4 (size: 0x4)
    bool ShieldMaxIsPercentageOfMaxHP;                                                // 0x03E8 (size: 0x1)
    class UObject* InitialApplierObject;                                              // 0x03F0 (size: 0x8)
    float IncomingDamageScalar;                                                       // 0x03F8 (size: 0x4)
    TArray<FName> ShieldedTags;                                                       // 0x0400 (size: 0x10)
    class UPhysicalMaterial* PhysMatOverride;                                         // 0x0410 (size: 0x8)
    FName PhysMatShieldMatParamName;                                                  // 0x0418 (size: 0x8)
    float PhysMatAnimationTweenTime;                                                  // 0x0420 (size: 0x4)
    float PhysMatAnimationExponent;                                                   // 0x0424 (size: 0x4)
    float ShieldMaterialMinValue;                                                     // 0x0428 (size: 0x4)
    float ShieldMaterialMaxValue;                                                     // 0x042C (size: 0x4)
    FWeakAudioComponentGunfire TrackedActiveSound;                                    // 0x0430 (size: 0x8)
    FName ShieldBreakStateName;                                                       // 0x0438 (size: 0x8)
    bool FinishActionOnBroken;                                                        // 0x0440 (size: 0x1)
    bool ShouldDecay;                                                                 // 0x0441 (size: 0x1)
    float DecayRate;                                                                  // 0x0444 (size: 0x4)
    bool ShouldRegen;                                                                 // 0x0448 (size: 0x1)
    FStatValue ShieldRegenRate;                                                       // 0x044C (size: 0xC)
    FStatValue ShieldRegenDelay;                                                      // 0x0458 (size: 0xC)
    FStatValue ShieldBrokenRegenDelay;                                                // 0x0464 (size: 0xC)
    FActionShieldOnHit OnHit;                                                         // 0x0478 (size: 0x10)
    void OnShieldHitDelegate();
    FActionShieldOnShieldValueChanged OnShieldValueChanged;                           // 0x0488 (size: 0x10)
    void OnShieldPctDeltaDelegate(float CurrentPct, float CurrentValue);
    FActionShieldOnShieldMaxChanged OnShieldMaxChanged;                               // 0x0498 (size: 0x10)
    void OnShieldDeltaDelegate(float CurrentValue);
    FActionShieldOnShieldBroken OnShieldBroken;                                       // 0x04A8 (size: 0x10)
    void OnShieldHitDelegate();
    FActionShieldOnShieldValueClampedFromStats OnShieldValueClampedFromStats;         // 0x04B8 (size: 0x10)
    void OnShieldDeltaDelegate(float CurrentValue);

    void ShieldBreak();
    void SetShieldValue(float Amount);
    void SetShieldMax(float Amount);
    void PlaySound(FSoundGunfire SoundEvent, bool StoreSound);
    void OnRep_ShieldValue();
    void OnRep_ShieldMax();
    float GetShieldPct();
    float GetShieldMax();
    void DamageShieldMatAmount(float Amount);
    void ClientShieldHit();
    float ClampShieldValue();
    void ApplyShieldDelta(float Delta);
    void ApplyShieldDamage(FDamageInfo& ShieldDamageInfo);
    void AnimateShieldChange(float From, float To);
}; // Size: 0x4C8

class UActionTeleport : public UActionBase
{
    FVector TargetLocation;                                                           // 0x03A8 (size: 0x18)
    float TeleportDelay;                                                              // 0x03C0 (size: 0x4)
    float TeleportDuration;                                                           // 0x03C4 (size: 0x4)
    float ReappearDelay;                                                              // 0x03C8 (size: 0x4)
    bool bAutoHideActor;                                                              // 0x03CC (size: 0x1)
    TSubclassOf<class UCameraState> TeleportCamera;                                   // 0x03D0 (size: 0x8)
    float CameraBlendIn;                                                              // 0x03D8 (size: 0x4)
    float CameraBlendOut;                                                             // 0x03DC (size: 0x4)
    bool bFaceTarget;                                                                 // 0x03E0 (size: 0x1)
    bool bMoveCameraOverTime;                                                         // 0x03E1 (size: 0x1)
    float CameraSnapMaxPitch;                                                         // 0x03E4 (size: 0x4)
    bool ResetStateOnEnterTeleport;                                                   // 0x03E8 (size: 0x1)
    float ElapsedTime;                                                                // 0x03EC (size: 0x4)
    FVector InitialLocation;                                                          // 0x03F0 (size: 0x18)
    bool bTeleportInitialized;                                                        // 0x0408 (size: 0x1)
    bool bTeleportFinalized;                                                          // 0x040A (size: 0x1)
    TArray<class USceneComponent*> HiddenComponents;                                  // 0x0410 (size: 0x10)

    void TryInitializeTeleport();
    void TryFinalizeTeleport();
    void ServerFinishTeleport(FVector FinalLocation);
    void ServerBeginTeleport(class AActor* Target, FVector FinalLocation);
    void OverrideTeleportLocation(FVector& OutTargetLocation);
    void OnTeleportEnd(FVector FinalLocation);
    void OnTeleportBegin(FVector FinalLocation);
    void MulticastFinishTeleport(FVector NewLocation);
    void MulticastBeginTeleport(class AActor* Target, FVector NewLocation);
    void ClearTeleportCamera();
    bool CanTeleport();
}; // Size: 0x448

class UAnimNotify_ShowLastUsedItem : public UAnimNotify
{
    bool bShowItem;                                                                   // 0x0038 (size: 0x1)

}; // Size: 0x40

class UArchetypeAward : public UAccountAward
{
    TSoftClassPtr<URemnantArchetype> Archetype;                                       // 0x0080 (size: 0x30)

    TSoftClassPtr<AItem> GetEngramItem();
    TSoftClassPtr<UArchetype> GetArchetypeTrait();
}; // Size: 0xB0

class UBoardPositionState : public UWeightedGraphNode
{
    FBoardPositionInfo BoardSlotInfo;                                                 // 0x0028 (size: 0x28)

}; // Size: 0x50

class UBossRushComponent_Base : public UActorComponent
{
    class UDataTable* BRBuffTable;                                                    // 0x00A0 (size: 0x8)

    void Reset();
    void RefreshStoredBuffInfo(TSubclassOf<class UActionBase> ActionFilterClass);
    FBossRushDataTableRow GetRowDataByNameID(FName NameID);
    TArray<FName> GetBuffOptions();
    TSubclassOf<class UActionBuff> GetActionByNameID(FName NameID);
    void DoBuff(FName RowName);
    FName ChooseBuff(TArray<FPotentialBuff> PotentialBuffs);
    bool CanGetBuff(TSubclassOf<class UActionBase> ActionClass);
    bool CanGetAnyBuff();
}; // Size: 0xB8

class UDamageClassBuildup : public UDamageClass
{
    EBuildupMethod Method;                                                            // 0x0080 (size: 0x1)
    float Value;                                                                      // 0x0084 (size: 0x4)
    float Scale;                                                                      // 0x0088 (size: 0x4)
    class UCurveFloat* Curve;                                                         // 0x0090 (size: 0x8)

    float GetBuildupValue(const FDamageInfo& DamageInfo, float CurrentBuildup);
}; // Size: 0x98

class UEmote : public UObject
{
    FName StateName;                                                                  // 0x0028 (size: 0x8)
    FText Label;                                                                      // 0x0030 (size: 0x18)
    TSoftObjectPtr<UTexture2D> Icon;                                                  // 0x0048 (size: 0x30)
    bool bOverrideAudio;                                                              // 0x0078 (size: 0x1)
    FName SoundSetID;                                                                 // 0x007C (size: 0x8)
    FText SubtitleText;                                                               // 0x0088 (size: 0x18)

    class UTexture2D* GetIcon(class UEmotesComponent* Emotes, FName Reason);
}; // Size: 0xA0

class UEmoteAward : public UAccountAward
{
    TSoftClassPtr<UEmote> Emote;                                                      // 0x0080 (size: 0x30)

}; // Size: 0xB0

class UEmotesComponent : public UActorComponent
{
    FEmotesComponentOnIconLoaded OnIconLoaded;                                        // 0x00A0 (size: 0x10)
    void OnIconLoadedEvent(TSubclassOf<class UEmote> Emote, class UTexture2D* Icon);
    TArray<class TSubclassOf<UEmote>> Slots;                                          // 0x00B0 (size: 0x10)
    TArray<class TSubclassOf<UEmote>> UnlockedEmotes;                                 // 0x00C0 (size: 0x10)
    TArray<FEmoteIconState> IconStates;                                               // 0x00D0 (size: 0x10)

    void UnlockEmote(TSubclassOf<class UEmote> NewEmote);
    void SlotEmote(int32 Slot, TSubclassOf<class UEmote> Emote);
    void ServerUpdateSlots(const TArray<class TSubclassOf<UEmote>>& NewSlots);
    void ServerUnlockEmote(TSubclassOf<class UEmote> Emote);
    class UTexture2D* RequestEmoteIcon(TSubclassOf<class UEmote> Emote, FName Reason);
    void OnLoadIcon(TSubclassOf<class UEmote> Emote);
    bool HasEmote(TSubclassOf<class UEmote> Emote);
    TArray<class UEmote*> GetUnlockedEmotes(const TArray<class TSubclassOf<UEmote>>& IgnoreList);
    class UEmote* GetEmoteForSlot(int32 Index);
    void ClearEmoteIcon(TSubclassOf<class UEmote> Emote, FName Reason);
    void ClearAllEmoteIcons(FName Reason);
}; // Size: 0xE0

class UEnvQueryTest_InZone : public UEnvQueryTest
{
    float ZonePadding;                                                                // 0x01F8 (size: 0x4)

}; // Size: 0x200

class UFlashlightInstanceData : public UEquipmentInstanceData
{
    float Charge;                                                                     // 0x0060 (size: 0x4)
    bool Depleted;                                                                    // 0x0064 (size: 0x1)
    bool On;                                                                          // 0x0065 (size: 0x1)

}; // Size: 0x68

class UFlashlightLOSTaggingComponent : public UActorComponent
{
    TArray<FName> LightOverlapTags;                                                   // 0x00A0 (size: 0x10)
    class UPrimitiveComponent* OverlapComponent;                                      // 0x00C8 (size: 0x8)

    bool LightEndOverlap(class AActor* Actor);
    void LightBeginOverlap(class AActor* Actor);
    void EnableOverlapCheck(class UPrimitiveComponent* Primitive);
    void DisableOverlapCheck();
}; // Size: 0xD0

class UGameReadyCondition : public UCondition
{
}; // Size: 0x30

class UGreyHealthComponent : public UActorComponent
{
    FName GreyHealthRate;                                                             // 0x00A0 (size: 0x8)
    FName GreyHealthRegen;                                                            // 0x00A8 (size: 0x8)
    FName GreyHealthBonusSegments;                                                    // 0x00B0 (size: 0x8)
    FName ForcedGreyHealthPercentStatName;                                            // 0x00B8 (size: 0x8)
    int32 InitialGreyhealthSegments;                                                  // 0x00C0 (size: 0x4)
    float TimeThresholdForMultiHitGrouping;                                           // 0x00C4 (size: 0x4)
    float TimeAfterHitForRegenStart;                                                  // 0x00C8 (size: 0x4)
    FGreyHealthComponentOnGreyHealthChanged OnGreyHealthChanged;                      // 0x00D0 (size: 0x10)
    void GreyHealthDeltaDelegate(class UGreyHealthComponent* Component, float Delta);
    FGreyHealthComponentOnComponentActiveStateChanged OnComponentActiveStateChanged;  // 0x00E0 (size: 0x10)
    void GreyHealthDelegate(class UGreyHealthComponent* Component);
    FGreyHealthComponentOnServerGreyHealthHealedOwnerHealth OnServerGreyHealthHealedOwnerHealth; // 0x00F0 (size: 0x10)
    void GreyHealthDeltaDelegate(class UGreyHealthComponent* Component, float Delta);
    bool GreyHealthDisabled;                                                          // 0x0100 (size: 0x1)
    TArray<float> GreyHealthSegments;                                                 // 0x0108 (size: 0x10)

    void Reset(float InitialValue, bool Notify);
    void OnRep_GreyHealth(const TArray<float>& PreviousSegments);
    void OnPostComputeStats();
    void OnOwnerHealthRegen(class ACharacterGunfire* Character, float RegenAmount);
    void OnOwnerHealed(const FHealingInfo& HealingInfo);
    void OnOwnerDamageTaken(const FDamageInfo& DamageInfo);
    bool IsGreyHealthDisabled();
    int32 GetNumSegments();
    int32 GetMaxSegments();
    float GetHealableGreyHealth();
    class UGreyHealthComponent* GetGreyHealthComponent(class AActor* Actor);
    float GetGreyHealth();
    float GetForcedGreyHealthPercent();
    FString GetDebugInfo(int32 DebugLevel);
    bool CanRegenHealth();
    void ApplyDeltaReplicated(float Delta);
    void ApplyDelta(float Delta);
    void Append(float AppendAmount, bool CreateNewSegment, bool Notify);
}; // Size: 0x128

class UGunObstructionCondition : public UCondition
{
    EGunObstructionTypes Type;                                                        // 0x0030 (size: 0x1)
    bool bInObstructedState;                                                          // 0x0031 (size: 0x1)

}; // Size: 0x38

class UGunnerAnimInstance : public URemnantAnimInstance
{
    bool bIsTurning;                                                                  // 0x0E58 (size: 0x1)
    bool bIsTurningRight;                                                             // 0x0E59 (size: 0x1)
    float TurnSpeedAlpha;                                                             // 0x0E5C (size: 0x4)
    bool bIsAimingForward;                                                            // 0x0E60 (size: 0x1)
    bool bNeedsTargetAlign;                                                           // 0x0E61 (size: 0x1)
    float TurnSpeedRef;                                                               // 0x0E64 (size: 0x4)
    float AimForwardRef;                                                              // 0x0E68 (size: 0x4)
    bool bCheckTargetAlign;                                                           // 0x0E6C (size: 0x1)
    FName TargetAlignTag;                                                             // 0x0E70 (size: 0x8)
    EWindupState WindupState;                                                         // 0x0E78 (size: 0x1)
    float OverdrawnAlpha;                                                             // 0x0E7C (size: 0x4)

}; // Size: 0xE80

class UItemAward : public UAccountAward
{
    TSoftClassPtr<AItem> Item;                                                        // 0x0080 (size: 0x30)
    int32 Level;                                                                      // 0x00B0 (size: 0x4)
    bool bAutoEquip;                                                                  // 0x00B4 (size: 0x1)

}; // Size: 0xB8

class UItemCategory_PlayerQuest : public UItemCategory_Quest
{
}; // Size: 0x48

class UItemCategory_Quest : public UItemCategory
{
}; // Size: 0x48

class ULadderObstructionCondition : public UCondition
{
    float Range;                                                                      // 0x0030 (size: 0x4)
    bool TestLOS;                                                                     // 0x0034 (size: 0x1)
    bool ObstructionMustBeOnLadder;                                                   // 0x0035 (size: 0x1)
    ELadderDirection CheckDirection;                                                  // 0x0036 (size: 0x1)

}; // Size: 0x38

class ULegacyTraitsComponent : public UTraitsComponent
{
    ETraitProgressionType ProgressionType;                                            // 0x0198 (size: 0x1)

}; // Size: 0x1A0

class ULoadoutComponent : public UActorComponent
{
    float LoadoutUpdateDelay;                                                         // 0x00A0 (size: 0x4)
    FName LoadoutCooldown;                                                            // 0x00A4 (size: 0x8)
    float LoadoutCooldownDuration;                                                    // 0x00AC (size: 0x4)
    TArray<FLoadoutTemplateSlot> Slots;                                               // 0x00B0 (size: 0x10)
    FLoadoutComponentOnLoadoutLoaded OnLoadoutLoaded;                                 // 0x00C0 (size: 0x10)
    void OnLoadoutLoaded(class ULoadoutTemplate* Loadout);
    FLoadoutComponentOnLoadoutCommitted OnLoadoutCommitted;                           // 0x00D0 (size: 0x10)
    void OnLoadoutsUpdated(class ULoadoutTemplate* Loadout, int32 Index);
    FLoadoutComponentOnLoadoutCleared OnLoadoutCleared;                               // 0x00E0 (size: 0x10)
    void OnLoadoutsUpdated(class ULoadoutTemplate* Loadout, int32 Index);

    void UpdatePendingLoadout();
    bool SetDisplayNameForLoadout(class ULoadoutTemplate* Loadout, int32 Index, const FText& NewDisplayName);
    void ServerLoadLoadout(const FLoadoutRecord& ClientRecord);
    void RemoveObjectClassFromLoadouts(TSoftClassPtr<UObject> DeprecatedClass);
    bool LoadLoadout(class ULoadoutTemplate* Loadout, int32 Index);
    bool IsLoadoutEquipped(class ULoadoutTemplate* Loadout, int32 Index);
    bool IsLoadingLoadout();
    bool HasRecord(class ULoadoutTemplate* Loadout, int32 Index, bool bHasAnyEntries);
    int32 GetMaxRecordsForTemplate(class ULoadoutTemplate* Loadout);
    bool GetEntryForLoadoutSlot(class ULoadoutTemplate* Loadout, int32 Index, class ULoadoutSlot* Slot, FLoadoutRecordEntry& Entry);
    FText GetDisplayNameForLoadout(class ULoadoutTemplate* Loadout, int32 Index);
    bool CommitLoadout(class ULoadoutTemplate* Loadout, int32 Index);
    void ClientPostLoadLoadout(class ULoadoutTemplate* Loadout);
    bool ClearLoadout(class ULoadoutTemplate* Loadout, int32 Index);
    bool CanLoadLoadout();
}; // Size: 0x148

class ULoadoutEquipmentSlot : public ULoadoutSlot
{
    TSubclassOf<class UItemType> SlotType;                                            // 0x0058 (size: 0x8)
    FName SlotName;                                                                   // 0x0060 (size: 0x8)
    bool bRecordEquipmentMods;                                                        // 0x0068 (size: 0x1)

    class AEquipment* GetEquipment(class ACharacterGunfire* Character);
}; // Size: 0x70

class ULoadoutSlot : public UObject
{
    int32 Priority;                                                                   // 0x0030 (size: 0x4)
    FName NameID;                                                                     // 0x0034 (size: 0x8)
    FConditions Conditions;                                                           // 0x0040 (size: 0x18)

    bool ShouldLoadSlot(class ACharacterGunfire* Character);
    int32 GetRecordLevelForEntry(class ACharacterGunfire* Character, int32 RecordIndex, int32 EntryIndex);
    int32 GetNumEntriesForSlot(class ACharacterGunfire* Character, int32 RecordIndex);
    TSoftClassPtr<UObject> GetDisplayClassForEntry(class ACharacterGunfire* Character, int32 RecordIndex, int32 EntryIndex);
    TSoftClassPtr<UObject> GetDispalyClass(class ACharacterGunfire* Character, int32 RecordIndex);
}; // Size: 0x58

class ULoadoutTemplate : public UDataAsset
{
    TArray<class ULoadoutSlot*> Slots;                                                // 0x0038 (size: 0x10)

    class ULoadoutSlot* GetLoadoutSlotByNameID(FName NameID);
}; // Size: 0x48

class ULoadoutTraitSlot : public ULoadoutSlot
{
    int32 SlotIndex;                                                                  // 0x0058 (size: 0x4)
    TSubclassOf<class UTraitType> Type;                                               // 0x0060 (size: 0x8)

    class UTraitsComponent* GetTraitsComponent(class ACharacterGunfire* Character);
}; // Size: 0x68

class ULoreSubsystem : public UWorldSubsystem
{
    FLoreSubsystemOnLoreImageSetLoaded OnLoreImageSetLoaded;                          // 0x0030 (size: 0x10)
    void OnLoreImageSetLoaded(TSubclassOf<class ALoreItem> Lore);
    TArray<FLoreImageSetData> ImageSetRefs;                                           // 0x0040 (size: 0x10)

    void OnImageSetLoaded(class AActor* ContextActor, FSoftObjectPath ImageSetPath);
    void OnContextActorEndPlay(class AActor* ContextActor, TEnumAsByte<EEndPlayReason::Type> EndPlayReason);
    void InitializeLoreImageSet(class AActor* LifetimeContextActor, TSubclassOf<class ALoreItem> LoreClass);
    class ULoreSubsystem* GetInstance(const class UObject* WorldContextObject);
}; // Size: 0x50

class UMinionComponent : public UActorComponent
{
    class AActor* Summoner;                                                           // 0x00A0 (size: 0x8)
    FMinionComponentMinionDestroyedEvent MinionDestroyedEvent;                        // 0x00A8 (size: 0x10)
    void MinionDestroyDelegate(class UMinionComponent* Component);
    FMinionComponentDisplayDataUpdated DisplayDataUpdated;                            // 0x00B8 (size: 0x10)
    void MinionDisplayDelegate(class UMinionComponent* Component);
    class UTexture2D* DisplayIcon;                                                    // 0x00C8 (size: 0x8)

    void SetValid(bool IsMinionValid);
    void NotifyDisplayDataUpdated();
    bool IsValidMinion();
    float GetSummonerStat(FName StatName);
    float GetSpawnTime();
    int32 GetMaxMinionsForCause(class AActor* Cause, int32 Bonus);
    void DestroyMinion();
    void BroadcastSummonEvent(FName EventName, class AActor* RelevantEventTarget);
}; // Size: 0xD8

class UPingEmoteSubContext : public UPingSubContext
{
    int32 EmoteIndex;                                                                 // 0x0080 (size: 0x4)

}; // Size: 0x88

class UPingRequestSubContext : public UPingSubContext
{
    EPingSubRequestType RequestType;                                                  // 0x0080 (size: 0x1)
    float RequestDuration;                                                            // 0x0084 (size: 0x4)
    class UTexture2D* RequestHudIcon;                                                 // 0x0088 (size: 0x8)

}; // Size: 0x90

class UPingSubContext : public UObject
{
    uint8 PingType;                                                                   // 0x0028 (size: 0x1)
    ETownLock TownLock;                                                               // 0x0029 (size: 0x1)
    class UTexture2D* Icon;                                                           // 0x0030 (size: 0x8)
    class UTexture2D* WorldIconOverride;                                              // 0x0038 (size: 0x8)
    bool ShouldOverrideWorldColor;                                                    // 0x0040 (size: 0x1)
    FColor WorldObjectColorOverride;                                                  // 0x0044 (size: 0x4)
    FText SubContextText;                                                             // 0x0048 (size: 0x18)
    FName SoundSetID;                                                                 // 0x0060 (size: 0x8)
    FText SubtitleText;                                                               // 0x0068 (size: 0x18)

    bool IsValidForPingType(EGamePingType Type);
}; // Size: 0x80

class UPlayStateEffect_TeleportPause : public UPlayStateEffect
{
    bool bWaitForTeleport;                                                            // 0x0030 (size: 0x1)

}; // Size: 0x38

class UPlayersNearbyCondition : public UCondition
{
    float Range;                                                                      // 0x0030 (size: 0x4)
    bool TestLOS;                                                                     // 0x0034 (size: 0x1)

}; // Size: 0x38

class UPreservedUserWidget : public UUserWidget
{
}; // Size: 0x290

class UPrismHasBeenFedCondition : public UCondition
{
}; // Size: 0x30

class UPrismHasMythicSegmentCondition : public UCondition
{
}; // Size: 0x30

class UPrismHasNumSegmentsCondition : public UCondition
{
    int32 RequiredSements;                                                            // 0x0030 (size: 0x4)
    int32 RequiredSegmentsLevel;                                                      // 0x0034 (size: 0x4)
    int32 RequiredComboSements;                                                       // 0x0038 (size: 0x4)
    int32 RequiredSegmentsOfCategory;                                                 // 0x003C (size: 0x4)
    TArray<EPrismSegmentCategory> RequiredCategories;                                 // 0x0040 (size: 0x10)
    TArray<EPrismSegmentCategory> CategoriesThatCountTwice;                           // 0x0050 (size: 0x10)

}; // Size: 0x60

class UPrismHasSegmentCondition : public UCondition
{
    FName SegmentNameID;                                                              // 0x0030 (size: 0x8)
    int32 RequiredLevel;                                                              // 0x0038 (size: 0x4)
    int32 RequiredRarity;                                                             // 0x003C (size: 0x4)
    EPrismSegmentCategory RequiredCategory;                                           // 0x0040 (size: 0x1)
    bool RequiredComboSegment;                                                        // 0x0041 (size: 0x1)

}; // Size: 0x48

class UPrismIsLevelCondition : public UCondition
{
    int32 RequiredLevel;                                                              // 0x0030 (size: 0x4)
    bool IncludeStackedLevels;                                                        // 0x0034 (size: 0x1)

}; // Size: 0x38

class UPrismSegmentDataObject : public UObject
{

    void OnPostComputeStats(class AActor* OwningCharacter, int32 ComputeLevel);
    void OnComputeStats(class AActor* OwningCharacter, int32 ComputeLevel);
    void ModifyPrismInspectInfo(int32 InspectLevel, FInspectInfo& Info);
}; // Size: 0x28

class UPrismStoneInstanceData : public UEquipmentModInstanceData
{
    TArray<FPrismSegment> CurrentSegments;                                            // 0x0058 (size: 0x10)
    int32 CurrentSeed;                                                                // 0x0068 (size: 0x4)
    bool PendingRoll;                                                                 // 0x006C (size: 0x1)
    TArray<FFeedData> CurrentFeedData;                                                // 0x0070 (size: 0x10)
    bool HasBeenFed;                                                                  // 0x0080 (size: 0x1)
    float PendingExperience;                                                          // 0x0084 (size: 0x4)
    float PendingMaxExperience;                                                       // 0x0088 (size: 0x4)
    bool CalculatedPendingMaxExp;                                                     // 0x008C (size: 0x1)

}; // Size: 0x90

class UQuestItemAwardRecipe : public UCraftingRecipe_Base
{
    TSoftClassPtr<AItem> Award;                                                       // 0x0150 (size: 0x30)
    ERemnantQuestRewardType RewardType;                                               // 0x0180 (size: 0x1)
    int32 AwardLevel;                                                                 // 0x0184 (size: 0x4)
    int32 AwardQuantity;                                                              // 0x0188 (size: 0x4)
    bool bAutoEquip;                                                                  // 0x018C (size: 0x1)
    bool bSkipDuplicates;                                                             // 0x018D (size: 0x1)
    bool bWantsSaveOnAward;                                                           // 0x018E (size: 0x1)

}; // Size: 0x190

class UQuestItemType : public UItemType
{
    TSoftClassPtr<ARemnantQuest> Quest;                                               // 0x0088 (size: 0x30)

}; // Size: 0xB8

class UQuestRecords : public UObject
{
    EQuestMode QuestMode;                                                             // 0x0028 (size: 0x1)
    int32 Seed;                                                                       // 0x002C (size: 0x4)
    int32 ID;                                                                         // 0x0030 (size: 0x4)
    int32 LastActiveIdx;                                                              // 0x0034 (size: 0x4)
    TArray<class UPlayerRecords*> PlayerRecords;                                      // 0x0038 (size: 0x10)

}; // Size: 0x48

class URadialShortcutComponent : public UActorComponent
{
}; // Size: 0xA0

class URasterWidgetComponent : public UWidgetComponent
{
    class UMaterialInterface* MaterialOverride;                                       // 0x06E0 (size: 0x8)

    class UTexture* GetWidgetTexture();
    void ForceRedraw();
    class UMaterialInstanceDynamic* CreateWidgetMaterial(class UPrimitiveComponent* Primitive, class UMaterialInterface* SourceMaterial, FName MaterialTextureName, int32 ElementIndex);
}; // Size: 0x6F0

class URemnantAnalogCursorManager : public UGunfireAnalogCursorManager
{
    FRemnantAnalogCursorManagerOnAnalogCursorStateChanged OnAnalogCursorStateChanged; // 0x00A8 (size: 0x10)
    void OnAnalogCursorStateChanged(bool CursorActive);
    class UWidget* CachedSnapWidget;                                                  // 0x00F0 (size: 0x8)

    void UpdateCachedCursorLockMode();
    void SnapToWidget(class UUserWidget* WidgetToSnap, bool bUseCursorTarget, const FVector2D& OverrideSnapPoint);
    class URemnantAnalogCursorManager* GetInstance(const class UObject* WorldContextObject);
}; // Size: 0x108

class URemnantAnimInstance : public UAnimInstanceGunfire
{
    bool bIsStopped;                                                                  // 0x0E30 (size: 0x1)
    bool bIsJogging;                                                                  // 0x0E31 (size: 0x1)
    bool bIsSprinting;                                                                // 0x0E32 (size: 0x1)
    bool bIsMovingForward;                                                            // 0x0E33 (size: 0x1)
    bool bNoLookPose;                                                                 // 0x0E34 (size: 0x1)
    float JogRef;                                                                     // 0x0E38 (size: 0x4)
    float SprintRef;                                                                  // 0x0E3C (size: 0x4)
    bool bComputeMoveDirection;                                                       // 0x0E40 (size: 0x1)
    float MoveForwardRef;                                                             // 0x0E44 (size: 0x4)
    bool bNeedsLookPose;                                                              // 0x0E48 (size: 0x1)
    FName NoLookPoseTag;                                                              // 0x0E4C (size: 0x8)

}; // Size: 0xE60

class URemnantArchetype : public UObject
{
    FText Label;                                                                      // 0x0028 (size: 0x18)
    FName NameID;                                                                     // 0x0040 (size: 0x8)
    FText Description;                                                                // 0x0048 (size: 0x18)
    FText BriefDescription;                                                           // 0x0060 (size: 0x18)
    TArray<FText> FlavorTags;                                                         // 0x0078 (size: 0x10)
    int32 Difficulty;                                                                 // 0x0088 (size: 0x4)
    class UTexture2D* Image;                                                          // 0x0090 (size: 0x8)
    TSoftClassPtr<UArchetype> Archetype;                                              // 0x0098 (size: 0x30)
    TSoftClassPtr<AItem> Engram;                                                      // 0x00C8 (size: 0x30)
    TArray<class TSubclassOf<AItem>> StartingGear;                                    // 0x00F8 (size: 0x10)
    TArray<FArchetypeStartingTrait> StartingTraits;                                   // 0x0108 (size: 0x10)
    TArray<FName> UITags;                                                             // 0x0118 (size: 0x10)

    TSoftClassPtr<AItem> GetEngramItem(TSoftClassPtr<URemnantArchetype> ArchetypeSoft);
    TSoftClassPtr<UArchetype> GetArchetypeTrait(TSoftClassPtr<URemnantArchetype> ArchetypeSoft);
}; // Size: 0x128

class URemnantArchetypeTrait : public UArchetype
{
    TSubclassOf<class URemnantArchetype> RemnantArchetype;                            // 0x0168 (size: 0x8)

}; // Size: 0x178

class URemnantAssetManager : public UAssetManager
{
}; // Size: 0x4E8

class URemnantAssetManagerSettings : public UObject
{
    FString DLCPathPrefix;                                                            // 0x0028 (size: 0x10)
    TArray<FString> DLCsClearedForRelease;                                            // 0x0038 (size: 0x10)
    int32 DLCPakOffset;                                                               // 0x0048 (size: 0x4)
    TArray<FAssetPackageRedirection> AssetPakRedirection;                             // 0x0050 (size: 0x10)
    FString AssetsToIgnoreFile;                                                       // 0x0060 (size: 0x10)

}; // Size: 0x70

class URemnantCharacterManager : public UObject
{
    FRemnantCharacterManagerCharacterCreated CharacterCreated;                        // 0x0028 (size: 0x10)
    void CharacterCreatedDelegate(class USavedCharacter* Character);
    FRemnantCharacterManagerCharacterDeleted CharacterDeleted;                        // 0x0038 (size: 0x10)
    void CharactersDeletedDelegate();
    FRemnantCharacterManagerCharaterCreationFailed CharaterCreationFailed;            // 0x0048 (size: 0x10)
    void RequestFailedDelegate(int32 ErrorCode);
    FRemnantCharacterManagerCharacterLoadingFailed CharacterLoadingFailed;            // 0x0058 (size: 0x10)
    void RequestFailedDelegate(int32 ErrorCode);
    FRemnantCharacterManagerOnActiveCharacterChanged OnActiveCharacterChanged;        // 0x0068 (size: 0x10)
    void OnActiveCharacterChanged();
    TArray<class USavedCharacter*> TransientCharacters;                               // 0x0080 (size: 0x10)
    TMap<class APlayerController*, class USavedCharacter*> ClientCharacters;          // 0x0090 (size: 0x50)
    TArray<class TSubclassOf<UItemType>> NewCharacterEquipmentVisuals;                // 0x00E0 (size: 0x10)

    bool ShouldAwardHardcoreRewards(const class UObject* WorldContextObject);
    bool SetActiveCharacter(int32 ID);
    bool RestoreCharacters();
    bool ResolvePendingExit();
    bool IsHardcore(const class UObject* WorldContextObject);
    bool IsDeceasedCharacter(const class UObject* WorldContextObject);
    bool HasBackupCharacters();
    bool HasActiveCharacter();
    TArray<class USavedCharacter*> GetTransientCharacters();
    int32 GetMaxCharacterCount();
    TArray<class USavedCharacter*> GetCharacters();
    class URemnantCharacterManager* GetCharacterManager(const class UObject* WorldContextObject);
    class USavedCharacter* GetCharacterInfo(const class APlayerController* Controller);
    int32 GetCharacterCount();
    class USavedCharacter* GetCharacterAt(int32 Index);
    class USavedCharacter* GetCharacter(int32 ID);
    void GetActiveEquipmentVisuals(class USavedCharacter* CharacterInfo, TArray<class TSubclassOf<AItem>>& OutVisuals, TArray<uint8>& OutLevels, TArray<class TSubclassOf<AItem>>& OutSkins);
    class USavedCharacter* GetActiveCharacter();
    bool DeleteTransientCharacters();
    bool DeleteTransientCharacter(int32 ID);
    bool DeleteCharacter(int32 ID);
    class USavedCharacter* CreateTransientCharacter(FString Name, TSubclassOf<class USavedCharacter> SaveGameClass, int32& ErrorCode, bool SetActive, ERemnantCharacterType CharacterType, bool ShouldSkipIntro, TSoftClassPtr<URemnantArchetype> Archetype, TSoftClassPtr<URemnantArchetype> SecondaryArchetype, int32 StartingDifficulty, class USavedCharacter* ReferenceCharacter, const TArray<class TSubclassOf<UAccountAward>>& AllowedAccountAwards);
    class USavedCharacter* CreateCharacter(FString Name, TSubclassOf<class USavedCharacter> SaveGameClass, int32& ErrorCode, bool SetActive, ERemnantCharacterType CharacterType, bool ShouldSkipIntro, TSoftClassPtr<URemnantArchetype> Archetype, TSoftClassPtr<URemnantArchetype> SecondaryArchetype, int32 StartingDifficulty);
}; // Size: 0xF8

class URemnantCharacterSettings : public UObject
{
    EPIESelectionGender GenderSelection;                                              // 0x0028 (size: 0x1)

}; // Size: 0x30

class URemnantCheatManager : public UCheatManagerGunfire
{

    void UnlockAllWaypoints();
    void UnlockAllEmotes();
    void TravelToQuest(FString QuestName, FString ComponentName);
    void ToggleMinimap();
    void ToggleFogOfWar();
    void SpawnDebugQuest(FString NameOfBP, FString StartPoint);
    void SetQuestState(FString NameOfQuest, int32 QuestState, int32 QuestOutcome);
    void SetDifficulty(int32 Difficulty);
    void SetArchetype(FString NameOfBP, int32 ArchetypeLevel, int32 GearLevel, int32 Slot);
    void RaiseDifficulty();
    void LowerDifficulty();
    bool IsSettingArchetypeFromCheat(const class UObject* WorldContextObject);
    void GivePrismSegment(FString NameOfSegment, int32 LevelOverride);
    void GiveAccountAward(FString NameOfBP);
    void AddScrap(int32 Amount);
    void AddExperience(int32 Amount);
}; // Size: 0x1A8

class URemnantCursorPanel : public UCanvasPanel
{
    ECursorPanelType CursorPanelType;                                                 // 0x0188 (size: 0x1)
    float GravitySpeedMod;                                                            // 0x018C (size: 0x4)
    float OverrideGravityDistanceNormalized;                                          // 0x0190 (size: 0x4)
    float FrictionSpeedMod;                                                           // 0x0194 (size: 0x4)
    FRemnantCursorPanelOnCursorEnter OnCursorEnter;                                   // 0x0198 (size: 0x10)
    void OnCursorPanelEvent(class URemnantCursorPanel* CursorPanel);
    FRemnantCursorPanelOnCursorExit OnCursorExit;                                     // 0x01A8 (size: 0x10)
    void OnCursorPanelEvent(class URemnantCursorPanel* CursorPanel);
    FRemnantCursorPanelOnCursorHover OnCursorHover;                                   // 0x01B8 (size: 0x10)
    void OnCursorPanelEvent(class URemnantCursorPanel* CursorPanel);
    class URemnantCursorTarget* CachedLastHoveredTarget;                              // 0x0228 (size: 0x8)

    void DeregisterCursorTarget(class URemnantCursorTarget* Target);
}; // Size: 0x230

class URemnantCursorTarget : public UBorder
{
    float GravitySpeedMod;                                                            // 0x0318 (size: 0x4)
    FVector2D GravityAnchor;                                                          // 0x0320 (size: 0x10)
    float OverrideGravityDistanceTolerance;                                           // 0x0330 (size: 0x4)
    bool bFrictionOverrideActive;                                                     // 0x0334 (size: 0x1)
    float OverrideFrictionMod;                                                        // 0x0338 (size: 0x4)
    FRemnantCursorTargetOnCursorEnter OnCursorEnter;                                  // 0x0340 (size: 0x10)
    void OnCursorTargetEvent(class URemnantCursorTarget* CursorTarget);
    FRemnantCursorTargetOnCursorExit OnCursorExit;                                    // 0x0350 (size: 0x10)
    void OnCursorTargetEvent(class URemnantCursorTarget* CursorTarget);
    FRemnantCursorTargetOnCursorHover OnCursorHover;                                  // 0x0360 (size: 0x10)
    void OnCursorTargetEvent(class URemnantCursorTarget* CursorTarget);
    FRemnantCursorTargetOnBeginSnapToTarget OnBeginSnapToTarget;                      // 0x0370 (size: 0x10)
    void OnCursorTargetEvent(class URemnantCursorTarget* CursorTarget);
    TArray<class URemnantCursorPanel*> ParentPanels;                                  // 0x03A0 (size: 0x10)

    void ForceRefreshCachedVisibility();
    void CatchWidgetAnimStateChange(EAnimationState AnimState);
    void CatchRootVisibilityUpdate(ESlateVisibility NewVisibility, ESlateVisibility PrevVisibility);
}; // Size: 0x3C0

class URemnantDifficultyScalingComponent : public UDifficultyScalingComponent
{
}; // Size: 0x150

class URemnantFlyCameraState : public UFlyCameraState
{
    class AActor* PreviousLockActor;                                                  // 0x0110 (size: 0x8)

}; // Size: 0x118

class URemnantGameBoardAIComponent : public UActorComponent
{
    int32 RandomMovePercent;                                                          // 0x00A0 (size: 0x4)
    bool bScaleWithDifficulty;                                                        // 0x00A4 (size: 0x1)
    int32 DifficultyModifier;                                                         // 0x00A8 (size: 0x4)

}; // Size: 0xB0

class URemnantGameBoardComponent : public UWeightedGraphComponent
{
    FRemnantGameBoardComponentOnStartGame OnStartGame;                                // 0x0110 (size: 0x10)
    void OnStartGame(bool bIsResuming);
    FRemnantGameBoardComponentOnTurnStart OnTurnStart;                                // 0x0120 (size: 0x10)
    void OnTurnStateChanged(EBoardUser User);
    FRemnantGameBoardComponentOnTurnEnd OnTurnEnd;                                    // 0x0130 (size: 0x10)
    void OnTurnStateChanged(EBoardUser User);
    FRemnantGameBoardComponentOnPiecePositionUpdated OnPiecePositionUpdated;          // 0x0140 (size: 0x10)
    void OnPiecePositionUpdated(EBoardUser User, class AActor* UserPiece, FGraphPosition StartPosition, FVector StartWorldPosition, FGraphPosition EndPosition, FVector EndWorldPosition);
    FRemnantGameBoardComponentOnPieceAddedOrRemoved OnPieceAddedOrRemoved;            // 0x0150 (size: 0x10)
    void OnPieceModified(EBoardUser User, class AActor* UserPiece, FGraphPosition Position, bool bWasAdded);
    FRemnantGameBoardComponentOnPotentialMovePieceAddedOrRemoved OnPotentialMovePieceAddedOrRemoved; // 0x0160 (size: 0x10)
    void OnPieceModified(EBoardUser User, class AActor* UserPiece, FGraphPosition Position, bool bWasAdded);
    FRemnantGameBoardComponentOnPiecePositionReset OnPiecePositionReset;              // 0x0170 (size: 0x10)
    void OnPieceModified(EBoardUser User, class AActor* UserPiece, FGraphPosition Position, bool bWasAdded);
    FRemnantGameBoardComponentOnGameWon OnGameWon;                                    // 0x0180 (size: 0x10)
    void OnGameWon(EBoardUser User);
    TSubclassOf<class AActor> PlayerPieceBase;                                        // 0x0190 (size: 0x8)
    TSubclassOf<class AActor> PlayerPotentialMoveVisualBase;                          // 0x0198 (size: 0x8)
    TSubclassOf<class AActor> AIPieceBase;                                            // 0x01A0 (size: 0x8)
    bool bAllowDiagonalMovement;                                                      // 0x01A8 (size: 0x1)
    bool bSlotInfoDeterminesDiagonalMovement;                                         // 0x01A9 (size: 0x1)
    bool bScaleRulesByDifficulty;                                                     // 0x01AA (size: 0x1)
    FBoardRules GameRules;                                                            // 0x01AC (size: 0xC)
    TMap<int32, FBoardRules> DifficultyScaledGameRules;                               // 0x01B8 (size: 0x50)
    bool bUseDefaultConfiguration;                                                    // 0x0208 (size: 0x1)
    TArray<FBoardRow> DefaultConfiguration;                                           // 0x0210 (size: 0x10)
    TArray<FBoardRow> StartingConfiguration;                                          // 0x0220 (size: 0x10)
    bool bIsPlaying;                                                                  // 0x0232 (size: 0x1)
    EBoardUser CurrentTurn;                                                           // 0x0233 (size: 0x1)
    class AActor* CurrentAI;                                                          // 0x0238 (size: 0x8)
    class AActor* CurrentPlayer;                                                      // 0x0240 (size: 0x8)
    TArray<FCachedPotentialMovePieceInfo> CachedMoveVisualPieces;                     // 0x0250 (size: 0x10)
    TMap<class EBoardUser, class FCachedUserPiecePositions> CachedUserPieces;         // 0x0278 (size: 0x50)

    void UpdatePieceActorLocations();
    void StartTurn(bool bIsResuming);
    void StartGame(bool bResetBoardState, class AActor* Player, class AActor* Opponent);
    void PauseTurn();
    void OnRep_CurrentPlayer();
    bool IsGameInProgress();
    void GetPositionsForUser(EBoardUser User, TArray<FGraphPosition>& OutPositions);
    void EndTurn();
    void EndGame(bool bResetBoard, EBoardLayout GraphLayout);
}; // Size: 0x2D0

class URemnantGameBoardUserComponent : public UActorComponent
{
    class URemnantGameBoardComponent* GameBoard;                                      // 0x00A0 (size: 0x8)

    void ServerHandleGamePieceFocusEvent(class AActor* Actor, const FGraphPosition& TargetPosition, const FGraphPosition& RootPosition);
    void ServerCleanupGame();
    void NotifyGamePieceFocusEvent(class AActor* Actor, ECursorInteractType InteractType);
    void ClientUpdateMovePieces(const TArray<FCachedPotentialMovePieceInfo>& PositionInfo, bool bSetVisible, bool bApplyToAll, bool bClearInfo);
    void ClientSetPlayerControlsActive(bool bDoActivate);
    void ClientSetCursorBindings(bool bDoActivate);
    void ClientInitializeForGame(class URemnantGameBoardComponent* GameBoardComponent);
}; // Size: 0xA8

class URemnantGameInstance : public UGameInstanceGunfire
{
    class URemnantCharacterManager* CharacterManager;                                 // 0x02A0 (size: 0x8)

    void SetInFullscreenDialog(bool InDialog);
    void OnOnlinePrivilegeChecked();
    void OnMainMenuLoaded();
    void OnDeviceChanged(int32 ControllerId, EInputDevice NewDevice);
    void OnActiveProfileSet();
    void OnActiveProfileCleared();
    void NotifyMissingTravelEntitlements(const TArray<class TSubclassOf<UEntitlementType>>& MissingEntitlements);
    bool IsDemo();
    void Host();
    ERemnantDemoMode GetDemoMode();
    void DoAuth();
    void CheckConnectionStatusChanges();
}; // Size: 0x2D0

class URemnantGameType : public UObject
{
    FText Label;                                                                      // 0x0028 (size: 0x18)
    FText Description;                                                                // 0x0040 (size: 0x18)

}; // Size: 0x58

class URemnantOnlineUtil : public UObject
{

    void UpdateSessionCrossplayPlatformSetting(const class UObject* WorldContextObject);
    void SetModeFilter(int32 Mode);
    void SetDifficultyFilter(int32 Difficulty);
    FOnlineSessionDetailsRemnant GetOnlineSessionDetails(const FBlueprintSessionResult& SessionResult);
    FBlueprintSessionResult GetLocalSession(const class UObject* WorldContextObject);
}; // Size: 0x28

class URemnantPingManager : public UActorComponent
{
    FRemnantPingManagerOnCharacterPing OnCharacterPing;                               // 0x00A0 (size: 0x10)
    void OnCharacterPing(class AActor* Character, FActionPing Ping);
    FRemnantPingManagerOnPingRemoved OnPingRemoved;                                   // 0x00B0 (size: 0x10)
    void OnCharacterPing(class AActor* Character, FActionPing Ping);
    FRemnantPingManagerOnRequestPing OnRequestPing;                                   // 0x00C0 (size: 0x10)
    void OnRequestPing(class AActor* Character, FActionPing Ping);
    FRemnantPingManagerOnCharacterPingCooldown OnCharacterPingCooldown;               // 0x00D0 (size: 0x10)
    void OnCharacterPingCooldown(class AActor* Character, bool PingLocked);
    TArray<class AActor*> VOCoolDownActors;                                           // 0x00E0 (size: 0x10)
    TArray<class AActor*> PingCoolDownActors;                                         // 0x00F0 (size: 0x10)
    TMap<AActor*, uint8> CharacterPingAttempts;                                       // 0x0100 (size: 0x50)
    TMap<class AActor*, class FTimerHandle> CharacterPingCooldownHandles;             // 0x0150 (size: 0x50)
    TMap<class EGamePingType, class FPrimaryPingInfo> PingTypeMap;                    // 0x01A0 (size: 0x50)
    TArray<class UPingSubContext*> PingContextOptions;                                // 0x01F0 (size: 0x10)
    class UPingSubContext* PrimaryAmmoRequest;                                        // 0x0200 (size: 0x8)
    class UPingSubContext* SecondaryAmmoRequest;                                      // 0x0208 (size: 0x8)
    class UPingSubContext* HealingRequest;                                            // 0x0210 (size: 0x8)
    TSubclassOf<class UItemType> RangedWeaponType;                                    // 0x0228 (size: 0x8)
    TSubclassOf<class AItem> PrimaryAmmoClass;                                        // 0x0230 (size: 0x8)
    TSubclassOf<class AItem> SecondaryAmmoClass;                                      // 0x0238 (size: 0x8)
    TSubclassOf<class ARemnantPingActor> PingActorBP;                                 // 0x0240 (size: 0x8)
    float DefaultPingDuration;                                                        // 0x0248 (size: 0x4)
    float VoCooldownDuration;                                                         // 0x024C (size: 0x4)
    uint8 AllowedPingsPerInterval;                                                    // 0x0250 (size: 0x1)
    float PingCooldownDuration;                                                       // 0x0254 (size: 0x4)

    bool IsCharacterOnVOCooldown(class AActor* Character);
    bool IsCharacterOnPingCooldown(class AActor* Character);
    float GetRemainingCharacterPingCooldown(class AActor* Character);
    class URemnantPingManager* GetPingManager(const class UObject* WorldContextObject);
    bool GetPingFromCharacter(class AActor* Character, FActionPing& OutPing, int32& PingIndex);
    TArray<FActionPing> GetCurrentPings();
    void Client_UpdateCharacterPing(class AActor* Character, const FActionPing& NewPing);
    void Client_MarkPlayerSoloPing(class AActor* Character, const bool IsSolo);
}; // Size: 0x258

class URemnantPlayerInventoryComponent : public UPlayerInventoryComponent
{
    TArray<class TSubclassOf<AItem>> AutoTransferModsClasses;                         // 0x0298 (size: 0x10)
    TArray<TSoftClassPtr<AActor>> LimitInitialLevelClasses;                           // 0x02A8 (size: 0x10)
    TArray<class TSubclassOf<UItemType>> EquipmentVisualsSlotTypes;                   // 0x02B8 (size: 0x10)
    TSoftClassPtr<AItem> NullReferenceReplacementClass;                               // 0x02C8 (size: 0x30)
    FRemnantPlayerInventoryComponentOnUseMod OnUseMod;                                // 0x0308 (size: 0x10)
    void OnWeaponModUsedDelegate(class ACharacterGunfire* Character, class ARemnantWeaponMod* Mod);
    TMap<class TSubclassOf<AItem>, class TSubclassOf<UItemType>> ItemTypeOverrideMap; // 0x0318 (size: 0x50)

    void RemoveItemTypeOverride(TSubclassOf<class AItem> ItemBP);
    void RemoveItemsOnDeath();
    int32 ModifyLevelForNewItem(TSubclassOf<class AItem> ItemBP, int32 ItemLevel);
    int32 GetLevelForNewItem(class AActor* Actor, TSubclassOf<class AItem> ItemBP, int32 ItemLevel);
    class AEquipment* GetEquippedItemByType(const TSubclassOf<class UItemType> Type);
    void AddItemTypeOverride(TSubclassOf<class AItem> ItemBP, TSubclassOf<class UItemType> Type);
}; // Size: 0x368

class URemnantProgressionComponent : public UProgressionComponent
{
    FRemnantProgressionComponentOnExperienceGained OnExperienceGained;                // 0x0110 (size: 0x10)
    void OnExperienceGained(float Experience);

}; // Size: 0x128

class URemnantQuestAIDirector : public URemnantQuestComponent
{
    TArray<FEncounterGroup> Groups;                                                   // 0x02F0 (size: 0x10)
    bool IncludeZoneGroups;                                                           // 0x0300 (size: 0x1)
    FRemnantQuestAIDirectorOnSpawned OnSpawned;                                       // 0x0308 (size: 0x10)
    void QuestActorDelegate(class AActor* Actor);
    FRemnantQuestAIDirectorOnDestroyed OnDestroyed;                                   // 0x0318 (size: 0x10)
    void QuestActorDelegate(class AActor* Actor);
    FRemnantQuestAIDirectorOnAllSpawnsDestroyed OnAllSpawnsDestroyed;                 // 0x0328 (size: 0x10)
    void QuestManagerVoidDelegate();
    FRemnantQuestAIDirectorOnEncounterEvent OnEncounterEvent;                         // 0x0338 (size: 0x10)
    void QuestAIDirectorNamedEvent(FName EventName);

    void StopAllGroups(bool DestroyActiveSpawns);
    void SetSpawnTable(class USpawnTable* SpawnTable);
    void OnEncounterGroupRemoved(class UEncounterGroupInstance* EncounterGroup);
    void OnEncounterGroupActorSpawned(class UEncounterGroupInstance* EncounterGroup, class AActor* Actor);
    void OnEncounterGroupActorDead(class UEncounterGroupInstance* EncounterGroup, class AActor* Actor);
    bool HasActiveSpawns(bool IncludeQueuedSpawns);
    int32 GetTotalSpawns(bool IncludeQueuedSpawns);
    void EventPlayerExit(FEventRegionCharacter Character);
    void EventPlayerEnter(FEventRegionCharacter Character);
    void EventEncounterEvent(class UEncounterGroupInstance* EncounterGroup, FName EventName);
}; // Size: 0x360

class URemnantQuestComponent : public UQuestComponent
{

    bool IsZoneLoaded();
    class AZoneActor* GetZone();
    class ARemnantQuest* GetRemnantQuest();
    class URemnantQuestZone* GetQuestZone();
    class URemnantQuestTile* GetQuestTile();
    class URemnantQuestEntity* GetQuestEntity();
}; // Size: 0x2F0

class URemnantQuestEntity : public UQuestEntity
{
    class USpawnTable* SpawnTable;                                                    // 0x0380 (size: 0x8)
    TArray<FName> SpawnTags;                                                          // 0x0388 (size: 0x10)
    bool Transient;                                                                   // 0x0398 (size: 0x1)
    bool ForceSpawnIfNotFound;                                                        // 0x0399 (size: 0x1)
    bool WarpToSpawnPointOnLoad;                                                      // 0x039A (size: 0x1)
    bool PersistDestroyed;                                                            // 0x039B (size: 0x1)
    FName ActorNameID;                                                                // 0x039C (size: 0x8)
    TArray<FName> ActorTags;                                                          // 0x03A8 (size: 0x10)
    class USpawnTable* LootSpawnTable;                                                // 0x03B8 (size: 0x8)
    TArray<FName> LootSpawnTags;                                                      // 0x03C0 (size: 0x10)
    TSubclassOf<class UFaction> Faction;                                              // 0x03D0 (size: 0x8)
    TArray<class AActor*> Actors;                                                     // 0x03E8 (size: 0x10)
    TArray<FRemnantQuestEntityInfo> Spawns;                                           // 0x03F8 (size: 0x10)

    void ZoneUnloaded();
    void SetSpawnTable(class USpawnTable* NewSpawnTable, const TArray<FName>& NewSpawnTags);
    void SetFactionAffiliation(TSubclassOf<class UFaction> TargetFaction, EAffiliation Affiliation, bool Propogate);
    void SetFaction(TSubclassOf<class UFaction> NewFaction);
    void ResetSpawns();
    void ReactivateSpawns();
    void OnSpawnListLoaded();
    void OnDead(uint8 Reason, class ACharacterGunfire* Character, class AActor* Cause);
    void OnActorRegistered(class AActor* Actor);
    void OnActorDestroyed(class AActor* Actor);
    void OnActorDead(const FDamageInfo& DamageInfo);
    class AZoneActor* GetZone();
    class ARemnantQuest* GetRemnantQuest();
    class URemnantQuestZone* GetQuestZone();
    class URemnantQuestTile* GetQuestTile();
    TArray<class AActor*> GetActors();
}; // Size: 0x410

class URemnantQuestEntityDialog : public URemnantQuestComponent
{
    class UEventTree* Dialog;                                                         // 0x02F0 (size: 0x8)
    bool ShouldBeContextProviderForDefaultTree;                                       // 0x02F8 (size: 0x1)

    void OnActorSpawned(class AActor* Actor);
}; // Size: 0x300

class URemnantQuestEventRegion : public URemnantQuestComponent
{
    FName EventRegionNameID;                                                          // 0x02E8 (size: 0x8)
    FRemnantQuestEventRegionOnBegin OnBegin;                                          // 0x02F0 (size: 0x10)
    void EventRegionDelegate();
    FRemnantQuestEventRegionOnEnd OnEnd;                                              // 0x0300 (size: 0x10)
    void EventRegionDelegate();
    FRemnantQuestEventRegionOnPlayerEnter OnPlayerEnter;                              // 0x0310 (size: 0x10)
    void EventRegionPlayerDelegate(FEventRegionCharacter Player);
    FRemnantQuestEventRegionOnPlayerExit OnPlayerExit;                                // 0x0320 (size: 0x10)
    void EventRegionPlayerDelegate(FEventRegionCharacter Player);
    class UMusicSetAsset* MusicSet;                                                   // 0x0330 (size: 0x8)
    bool bOverrideExistingSet;                                                        // 0x0338 (size: 0x1)
    class AEventRegion* EventRegion;                                                  // 0x0340 (size: 0x8)

    void SetMusicState(EMusicState MusicState);
    void OnNotifyTakeDamage(const FDamageInfo& DamageInfo);
    void OnActorRegistered(class AActor* Actor);
    void LockEvent();
    bool IsEventRegionActive();
    bool IsComplete();
    TArray<class ARemnantCharacter*> GetPlayersInRegion();
    int32 GetNumPlayersInRegion();
    class ARemnantCharacter* GetFirstPlayerInRegion();
    class AEventRegion* GetEventRegion();
    FName GetAggroGroup();
    void EventPlayerExit(FEventRegionCharacter Player);
    void EventPlayerEnter(FEventRegionCharacter Player);
    void EventOnEnd();
    void EventOnBegin();
    void EventCharacterExit(class ACharacterGunfire* Character);
    void EventCharacterEnter(class ACharacterGunfire* Character);
    void End();
    void CompleteEvent();
    void Begin();
}; // Size: 0x350

class URemnantQuestLink : public URemnantQuestComponent
{
    FName QuestNameID;                                                                // 0x02E8 (size: 0x8)
    FName ComponentName;                                                              // 0x02F0 (size: 0x8)
    bool AutoLink;                                                                    // 0x02F8 (size: 0x1)
    TArray<FName> QuestTags;                                                          // 0x0300 (size: 0x10)
    TArray<FName> RequiredSlots;                                                      // 0x0310 (size: 0x10)
    bool IsMainPath;                                                                  // 0x0320 (size: 0x1)
    bool IsWorldMapLocation;                                                          // 0x0321 (size: 0x1)
    FName WorldMapID;                                                                 // 0x0324 (size: 0x8)
    int32 AutoLinkQuestID;                                                            // 0x032C (size: 0x4)

    void OnLinkDeactivated(class UQuestComponent* Component);
    void OnLinkActivated(class UQuestComponent* Component);
}; // Size: 0x330

class URemnantQuestManager : public UQuestManager
{
    class UVariables* RootQuestVariables;                                             // 0x00F8 (size: 0x8)
    FRemnantQuestManagerOnQuestLoaded OnQuestLoaded;                                  // 0x0100 (size: 0x10)
    void QuestManagerQuestDelegate(class AQuest* Quest);
    FRemnantQuestManagerOnQuestFailedToLoad OnQuestFailedToLoad;                      // 0x0110 (size: 0x10)
    void QuestManagerQuestDelegate(class AQuest* Quest);
    FRemnantQuestManagerOnQuestCheckpointSet OnQuestCheckpointSet;                    // 0x0120 (size: 0x10)
    void QuestVoidDelegate();
    FRemnantQuestManagerOnRootQuestActivated OnRootQuestActivated;                    // 0x0130 (size: 0x10)
    void QuestManagerQuestDelegate(class AQuest* Quest);
    TArray<FRemnantQuestEntry> RegisteredQuests;                                      // 0x0140 (size: 0x10)

    TArray<FRemnantQuestEntry> SortQuestList(const TArray<FRemnantQuestEntry>& QuestList);
    void ResetTransientRootQuests();
    void MarkOneShotRolled(const FRemnantQuestEntry& Quest);
    bool IsQuestValid(class ARemnantQuest* Quest, class AActor* Actor);
    bool IsOneShotRolled(const FRemnantQuestEntry& Quest);
    TArray<class ARemnantQuest*> GetRootQuests();
    class ARemnantQuest* GetRootQuestForSlot(int32 SlotID);
    TArray<FRemnantQuestEntry> GetRegisteredRootQuestsForMode(EQuestMode Mode);
    TArray<FRemnantQuestEntry> GetRegisteredRootQuests();
    TArray<FRemnantQuestEntry> GetRegisteredQuests();
    FRemnantQuestEntry GetRegisteredQuestByID(FString QuestID);
    FRemnantQuestEntry GetRegisteredQuestByClass(TSoftClassPtr<ARemnantQuest> QuestBP);
    void GetQuestsForActor(class AActor* Actor, bool IncludeInjectedQuests, TArray<class ARemnantQuest*>& Rtn);
    class UQuestObjective* GetCurrentQuestObjective(class ARemnantQuest* Quest);
    class ARemnantQuest* GetActiveRootQuest();
    void DestroyRootQuest(class ARemnantQuest* Quest);
    class ARemnantQuest* CreateRootQuest(int32 SlotID, FString QuestID, int32 Difficulty);
    bool ActivateRootQuest(class ARemnantQuest* Quest);
}; // Size: 0x150

class URemnantQuestRecordsComponent : public UQuestRecordsComponent
{
}; // Size: 0xB8

class URemnantQuestRecordsSubsystem : public UGameInstanceSubsystem
{

    float GetScoreForPlayer(class APlayerController* ContextPlayer, EQuestRecordsActiveState RecordsToGet, EQuestMode QuestMode);
    void GetScoreForAllPlayers(EQuestRecordsActiveState RecordsToGet, EQuestMode QuestMode, TMap<APlayerState*, float>& OutScores, float& SumTotal);
    class UQuestRecords* GetRecordsForQuest(EQuestRecordsActiveState RecordsToGet, EQuestMode QuestMode);
    void GetRandTopRecordsPerPlayer(EQuestRecordsActiveState RecordsToGet, EQuestMode QuestMode, TArray<FTopPlayerRecordData>& OutRecords);
    float GetExpForPlayer(class APlayerController* ContextPlayer, EQuestRecordsActiveState RecordsToGet, EQuestMode QuestMode);
    void GetExpForAllPlayers(EQuestRecordsActiveState RecordsToGet, EQuestMode QuestMode, TMap<APlayerState*, float>& OutExp, float& ExpTotal);
    void ApplyValue(class APlayerController* ContextPlayer, FName ID, float Value);
}; // Size: 0x48

class URemnantQuestSubQuest : public URemnantQuestComponent
{
    TSoftClassPtr<ARemnantQuest> QuestBP;                                             // 0x02E8 (size: 0x30)
    ERemnantQuestType QuestType;                                                      // 0x0318 (size: 0x1)
    TArray<FName> QuestTags;                                                          // 0x0320 (size: 0x10)
    TArray<FName> QuestExclusionTags;                                                 // 0x0330 (size: 0x10)
    float ChanceToSpawn;                                                              // 0x0340 (size: 0x4)
    bool Optional;                                                                    // 0x0344 (size: 0x1)
    bool SubquestIgnoresTileExclusivity;                                              // 0x0345 (size: 0x1)
    bool SubquestIgnoresTileIDRequirement;                                            // 0x0346 (size: 0x1)
    int32 LevelMin;                                                                   // 0x0348 (size: 0x4)
    bool LevelRemapping;                                                              // 0x034C (size: 0x1)
    int32 LevelRemappingMin;                                                          // 0x0350 (size: 0x4)
    int32 LevelRemappingMax;                                                          // 0x0354 (size: 0x4)
    int32 QuestID;                                                                    // 0x0358 (size: 0x4)
    FRemnantQuestSubQuestOnSubQuestComplete OnSubQuestComplete;                       // 0x0360 (size: 0x10)
    void QuestCompleteDelegate(class AQuest* Quest, EQuestResult Result);
    TSoftClassPtr<ARemnantQuest> QuestToSpawn;                                        // 0x0370 (size: 0x30)
    TSubclassOf<class ARemnantQuest> CachedQuest;                                     // 0x03A0 (size: 0x8)

    void SubQuestComplete(class AQuest* Quest, EQuestResult Result);
    void OnLinkDeactivated(class UQuestComponent* Component);
    void OnLinkActivated(class UQuestComponent* Component);
    class ARemnantQuest* GetSubQuest();
}; // Size: 0x3B0

class URemnantQuestTile : public URemnantQuestComponent
{
    FName TileNameID;                                                                 // 0x02E8 (size: 0x8)
    bool IsWorldMapLocation;                                                          // 0x02F0 (size: 0x1)
    FName WorldMapID;                                                                 // 0x02F4 (size: 0x8)
    bool IsMainPath;                                                                  // 0x02FC (size: 0x1)
    TArray<FName> TileTags;                                                           // 0x0300 (size: 0x10)
    TArray<FQuestTileDependency> TileDependencies;                                    // 0x0310 (size: 0x10)
    bool Exclusive;                                                                   // 0x0320 (size: 0x1)
    bool IsOptionalForPlacement;                                                      // 0x0321 (size: 0x1)
    FName OverrideTileTag;                                                            // 0x0324 (size: 0x8)
    TArray<FTileSpawnList> OverrideSpawnLists;                                        // 0x0330 (size: 0x10)
    uint8 OverrideFlags;                                                              // 0x0340 (size: 0x1)
    int32 TileID;                                                                     // 0x0344 (size: 0x4)
    FRemnantQuestTileOnSetTileActive OnSetTileActive;                                 // 0x0348 (size: 0x10)
    void QuestTileActiveDelegate(class URemnantQuestTile* QuestTile, bool Active);
    bool TileNotGenerated;                                                            // 0x0359 (size: 0x1)

    void SetTileActive(int32 ID, bool Active);
    class AActor* GetZoneLinkWithSubstring(FString SubString, bool bRequireMatch);
    class AActor* GetZoneLink(FName ZoneLinkNameID);
    bool GetTileAttribute(FName Key, FMapGenAttribute& Out);
}; // Size: 0x360

class URemnantQuestTrigger : public URemnantQuestComponent
{
    FName TriggerNameID;                                                              // 0x02E8 (size: 0x8)
    FRemnantQuestTriggerOnPlayerEnter OnPlayerEnter;                                  // 0x02F0 (size: 0x10)
    void QuestTriggerPlayerDelegate(class ARemnantCharacter* Player);
    FRemnantQuestTriggerOnPlayerExit OnPlayerExit;                                    // 0x0300 (size: 0x10)
    void QuestTriggerPlayerDelegate(class ARemnantCharacter* Player);
    class AQuestTrigger* Trigger;                                                     // 0x0310 (size: 0x8)

    void OnActorRegistered(class AActor* Actor);
    class AQuestTrigger* GetTrigger();
    TArray<class ARemnantCharacter*> GetPlayersInTrigger();
    int32 GetNumPlayersInTrigger();
    void EventPlayerExit(class ARemnantCharacter* Player);
    void EventPlayerEnter(class ARemnantCharacter* Player);
}; // Size: 0x320

class URemnantQuestWaveEncounter : public URemnantQuestComponent
{
    class USpawnTable* SpawnTable;                                                    // 0x02E8 (size: 0x8)
    TArray<FEncounterWave> Waves;                                                     // 0x02F0 (size: 0x10)
    FRemnantQuestWaveEncounterOnWaveComplete OnWaveComplete;                          // 0x0300 (size: 0x10)
    void QuestNameDelegate(FName NameID);
    FRemnantQuestWaveEncounterOnAllWavesComplete OnAllWavesComplete;                  // 0x0310 (size: 0x10)
    void QuestVoidDelegate();
    class AActor* EncounterTarget;                                                    // 0x0328 (size: 0x8)
    class AEventRegion* EventRegion;                                                  // 0x0330 (size: 0x8)
    class UEncounterInstance* EncounterInstance;                                      // 0x0338 (size: 0x8)

    void WaveComplete(class UEncounterInstance* Instance);
    void Stop(bool DestroyActiveSpawns);
    void SpawnWave();
    void Resume();
    void Pause();
    bool IsQuestWaveActive();
    void EventPlayerExit(FEventRegionCharacter Character);
    void EventPlayerEnter(FEventRegionCharacter Character);
    void EventOnEnd();
    void Begin(class AActor* Target);
}; // Size: 0x340

class URemnantQuestZone : public URemnantQuestComponent
{
    FText Label;                                                                      // 0x02F0 (size: 0x18)
    TSoftObjectPtr<UTexture2D> Image;                                                 // 0x0308 (size: 0x30)
    TSubclassOf<class UZoneDef> ZoneDef;                                              // 0x0338 (size: 0x8)
    bool Static;                                                                      // 0x0340 (size: 0x1)
    int32 RequestedID;                                                                // 0x0344 (size: 0x4)
    bool bForceLevelOffset;                                                           // 0x0348 (size: 0x1)
    FVector ForceLevelOffset;                                                         // 0x0350 (size: 0x18)
    TArray<TSoftObjectPtr<UWorld>> MapTemplates;                                      // 0x0368 (size: 0x10)
    class UTileSet* TileSet;                                                          // 0x0378 (size: 0x8)
    TArray<FTileSpawnList> SpawnLists;                                                // 0x0380 (size: 0x10)
    TSoftObjectPtr<UWorld> SkyBox;                                                    // 0x0390 (size: 0x30)
    TArray<FMapGenAttribute> Attributes;                                              // 0x03C0 (size: 0x10)
    FName ThemeTag;                                                                   // 0x03D0 (size: 0x8)
    int32 LevelMin;                                                                   // 0x03D8 (size: 0x4)
    FName AutoLinkStartTileID;                                                        // 0x03DC (size: 0x8)
    FName AutoLinkStartTransitionLinkID;                                              // 0x03E4 (size: 0x8)
    TArray<FName> Slots;                                                              // 0x03F0 (size: 0x10)
    FRemnantQuestZoneOnZoneLoaded OnZoneLoaded;                                       // 0x0400 (size: 0x10)
    void QuestVoidDelegate();
    FRemnantQuestZoneOnPreZoneUnloaded OnPreZoneUnloaded;                             // 0x0410 (size: 0x10)
    void QuestVoidDelegate();
    FRemnantQuestZoneOnZoneUnloaded OnZoneUnloaded;                                   // 0x0420 (size: 0x10)
    void QuestVoidDelegate();
    FRemnantQuestZoneOnPlayerEnteredZone OnPlayerEnteredZone;                         // 0x0430 (size: 0x10)
    void QuestZonePlayerDelegate(class ARemnantPlayerController* Controller);
    FRemnantQuestZoneOnPlayerExitedZone OnPlayerExitedZone;                           // 0x0440 (size: 0x10)
    void QuestZonePlayerDelegate(class ARemnantPlayerController* Controller);
    TArray<class URemnantQuestTile*> QuestTiles;                                      // 0x0450 (size: 0x10)
    bool OwnsZone;                                                                    // 0x0460 (size: 0x1)
    int32 ZoneID;                                                                     // 0x0464 (size: 0x4)
    bool AssetsGathered;                                                              // 0x0468 (size: 0x1)

    void ZoneUnloaded();
    void ZoneLoaded();
    void TravelToParent(FName Context);
    void SetSpawnTableOverride(class USpawnTable* SpawnTable);
    void PreZoneLoaded();
    void PlayerExitedZone(class APlayerController* Controller);
    void PlayerEnteredZone(class APlayerController* Controller);
    void ParentMapLoaded();
    void MapLoaded();
}; // Size: 0x480

class URemnantQuestZoneLink : public URemnantQuestComponent
{
    EZoneLinkType Type;                                                               // 0x02E8 (size: 0x1)
    FName ZoneLinkNameID;                                                             // 0x02EC (size: 0x8)
    FName Destination;                                                                // 0x02F4 (size: 0x8)
    bool GenerateZoneLink;                                                            // 0x02FC (size: 0x1)
    bool StartsActive;                                                                // 0x02FD (size: 0x1)
    bool CanBeRespawnLink;                                                            // 0x02FE (size: 0x1)
    bool IsMainPath;                                                                  // 0x02FF (size: 0x1)
    FName WorldMapID;                                                                 // 0x0300 (size: 0x8)
    TSubclassOf<class AActor> WaypointBP;                                             // 0x0308 (size: 0x8)
    FName WaypointSpawnPointTag;                                                      // 0x0310 (size: 0x8)
    FName Category;                                                                   // 0x0318 (size: 0x8)
    FText Label;                                                                      // 0x0320 (size: 0x18)
    TSoftObjectPtr<UTexture2D> Image;                                                 // 0x0338 (size: 0x30)
    bool OwnsLink;                                                                    // 0x0368 (size: 0x1)

    void TravelTo(FName Context);
    void SetWaypointDisabled(bool Disabled);
    void SetAsCheckpoint();
    void MulticastSetLinkDisabled(class AZoneActor* Zone, bool Disabled);
    void MulticastSetLinkActive(class AZoneActor* Zone, bool Active);
    void MapLoaded();
    TArray<FZoneLinkInfo> GetWaypointsForMapLocation(class AQuest* Quest, FName InWorldMapID);
    FZoneLinkInfo GetLinkInfo();
    void DestinationZoneLoaded();
    void DestinationMapLoaded();
    void DeactivateWaypoint();
    void ActivateWaypoint(bool SetAsRespawnPoint);
}; // Size: 0x370

class URemnantSaveGame : public USaveGameWorld
{
    bool NewGame;                                                                     // 0x0048 (size: 0x1)
    bool HasMainCampaign;                                                             // 0x0049 (size: 0x1)
    int32 LastActiveRootSlot;                                                         // 0x004C (size: 0x4)
    int32 ZoneIDGen;                                                                  // 0x0050 (size: 0x4)
    int32 QuestIDGen;                                                                 // 0x0054 (size: 0x4)
    TMap<FString, int32> QuestFailCount;                                              // 0x0058 (size: 0x50)
    TArray<FString> RolledOneShots;                                                   // 0x00A8 (size: 0x10)
    float TimePlayed;                                                                 // 0x00B8 (size: 0x4)

    float GetSavedTimePlayed();
    float GetCurrentTimePlayed(class UObject* WorldContextObject);
}; // Size: 0xC0

class URemnantSaveGameProfile : public USaveGameProfile
{
    TArray<class USavedCharacter*> Characters;                                        // 0x0048 (size: 0x10)
    int32 ActiveCharacterIndex;                                                       // 0x0058 (size: 0x4)
    bool bHasEverCompletedIntro;                                                      // 0x005C (size: 0x1)
    bool bNeedsCheatedSaveConfirmation;                                               // 0x005D (size: 0x1)
    FString CachedTwitchJWT;                                                          // 0x0060 (size: 0x10)
    EMatchmakingRegions SavedMatchmakingRegion;                                       // 0x0070 (size: 0x1)
    TArray<class TSubclassOf<UAccountAward>> AccountAwards;                           // 0x0078 (size: 0x10)
    TArray<FArchetypeEntitlement> ArchetypeEntitlements;                              // 0x0088 (size: 0x10)
    TArray<FItemEntitlement> ItemEntitlements;                                        // 0x0098 (size: 0x10)
    TArray<FAccountCurrencyInstance> AccountCurrencies;                               // 0x00A8 (size: 0x10)
    int32 SurvivalBossesKilled;                                                       // 0x00B8 (size: 0x4)
    int32 SurvivalCoopBossesKilled;                                                   // 0x00BC (size: 0x4)
    int32 SurvivalItemsAcquired;                                                      // 0x00C0 (size: 0x4)
    TMap<TSoftClassPtr<AQuest>, int32> SurvivalMiniBossQuestsCompleteMap;             // 0x00C8 (size: 0x50)
    TMap<TSoftClassPtr<AQuest>, int32> SurvivalWorldBossQuestsCompleteMap;            // 0x0118 (size: 0x50)

    bool UpdateAccountCurrency(TSubclassOf<class AItem> CurrencyType, int32 Quantity);
    bool HasAccountAward(TSubclassOf<class UAccountAward> Award);
    TArray<TSoftClassPtr<URemnantArchetype>> GetUnlockedArchetypes(bool bIncludedEntitledArchetypes);
    int32 GetAccountCurrencyForItemType(TSubclassOf<class AItem> CurrencyType);
    bool CheckHasEverCompletedIntro();
}; // Size: 0x168

class URemnantSequencerManager : public USequencerManager
{
}; // Size: 0x148

class URemnantSettings : public UObject
{
    float ModPowerSplashScalar;                                                       // 0x0028 (size: 0x4)
    float ModPowerSplashFromOtherModScalar;                                           // 0x002C (size: 0x4)
    float BonusModPower;                                                              // 0x0030 (size: 0x4)
    TSoftClassPtr<UDamageClass> ModDamageClass;                                       // 0x0038 (size: 0x30)
    bool bAnalogCursorOverridesMouseLock;                                             // 0x0068 (size: 0x1)
    EMouseLockMode AnalogCursorMouseLockMode;                                         // 0x0069 (size: 0x1)
    FCursorSettings AnalogCursorMovementSettings;                                     // 0x006C (size: 0x68)
    TArray<FDirectoryPath> QuestDirectoryBlacklist;                                   // 0x00D8 (size: 0x10)
    float PingDistance;                                                               // 0x00E8 (size: 0x4)
    TMap<EPlayerTravelState, float> TravelStateTimeouts;                              // 0x00F0 (size: 0x50)
    TArray<TSoftObjectPtr<UDataTable>> PrismSegmentDataTables;                        // 0x0140 (size: 0x10)
    FDateTime ReleaseDate;                                                            // 0x0150 (size: 0x8)
    FDateTime StudioDate;                                                             // 0x0158 (size: 0x8)
    int32 LanyardNumber;                                                              // 0x0160 (size: 0x4)

}; // Size: 0x168

class URemnantSilhouetteComponent : public USilhouetteComponent
{
}; // Size: 0xC8

class URemnantSkyboxManager : public UActorComponent
{
    TArray<FSkyboxModifierVolumeInfo> ModifierVolumes;                                // 0x00A0 (size: 0x10)
    FRemnantSkyboxManagerOnSkyboxManagerInit OnSkyboxManagerInit;                     // 0x00B0 (size: 0x10)
    void OnSkyboxManagerInit();
    class AActor* SkyboxRefActor;                                                     // 0x00C0 (size: 0x8)

    void RegisterSkyboxModifierVolume(class AActor* SkyboxModVolume);
    void RefreshModifierVolumes();
    void OnPlayerExitVolume(class UPrimitiveComponent* OverlappedComponent, class AActor* OtherActor, class UPrimitiveComponent* OtherComp, int32 OtherBodyIndex);
    void OnPlayerEnterVolume(class UPrimitiveComponent* OverlappedComponent, class AActor* OtherActor, class UPrimitiveComponent* OtherComp, int32 OtherBodyIndex, bool FromSweep, const FHitResult& SweepResult);
    bool IsPlayerInAnyModifierVolumes(class AActor* Player, class AActor* ExcludedVolume);
    void InitSkyboxManager(class AActor* SkyboxActor);
    class URemnantSkyboxManager* GetInstance(const class UObject* WorldContextObject);
}; // Size: 0xC8

class URemnantSpawnTableManager : public USpawnTableManager
{
}; // Size: 0x48

class URemnantStateCameraComponent : public UStateCameraComponent
{
}; // Size: 0x2B30

class URemnantTrait : public UTrait
{

    void SetTraitProgress(int32 Progress);
    int32 GetTraitProgress();
    TSubclassOf<class AItem> GetRelevantItemAsset();
}; // Size: 0x158

class URemnantTraitsComponent : public UTraitsComponent
{
    class UDataTable* ArchetypeNameTable;                                             // 0x0198 (size: 0x8)
    bool bUseTypeForSortPriority;                                                     // 0x01A0 (size: 0x1)
    bool bSortPropertyGreatestToLeast;                                                // 0x01A1 (size: 0x1)
    ETraitSortProperty TraitPropertySort;                                             // 0x01A2 (size: 0x1)
    TSubclassOf<class UTraitType> ArchetypeTraitType;                                 // 0x01A8 (size: 0x8)
    TArray<FTraitSortPriorityField> TraitSortType;                                    // 0x01B0 (size: 0x10)
    TArray<FTraitInfo> CachedSortedTraitList;                                         // 0x01E8 (size: 0x10)
    TArray<FTraitInfo> OwnedArchetypeTraits;                                          // 0x01F8 (size: 0x10)
    TSet<TSubclassOf<UTrait>> ArchetypeAddedTraits;                                   // 0x0208 (size: 0x50)

    bool IsInitializing();
    bool IsEquipmentTrait(FTraitInfo TraitInfo);
    bool IsArchetypeAppliedTrait(FTraitInfo TraitInfo);
    int32 GetTraitProgress(TSubclassOf<class UTrait> TraitBP);
    TArray<FTraitInfo> GetSortedTraitList();
    TArray<FTraitInfo> GetCustomSortedTraitList(class UDataTable* TraitSortTable);
    FText GetArchetypeNameForCombo(TSoftClassPtr<UTrait> ArchetypeA, TSoftClassPtr<UTrait> ArchetypeB);
    void CheckOnTraitUpdated(TSubclassOf<class UTrait> TraitBP);
    void CheckOnTraitRemoved(TSubclassOf<class UTrait> TraitBP);
    void CheckOnTraitLevelChanged(TSubclassOf<class UTrait> TraitBP, int32 Level);
    void CheckOnTraitAdded(TSubclassOf<class UTrait> TraitBP);
}; // Size: 0x258

class URemnantTutorial : public UPrimaryDataAsset
{

    void ShowTutorial(class APawn* Player, class AActor* ContextActor, bool bForceShow);
    void OnShowTutorial(class APawn* Player, class AActor* ContextActor, bool bForceShow);
}; // Size: 0x30

class URemnantUtil : public UObject
{

    bool IsZoneLinkValid(const FZoneLinkInfo& ZoneLink);
    bool IsValueEncodedReleaseHours(int32 Value, int32 SigDigits);
    bool IsGameSessionReady(const class UObject* WorldContextObject);
    bool IsGameSeedOverridden();
    class AActor* GetZoneLinkActor(const FZoneLinkInfo& ZoneLink);
    FTimespan GetYearsSinceStudioOpen();
    FTimespan GetTimeSinceRelease(int32 AdditionalHourDelta);
    class ULevel* GetRemnantMapGenLevelForActor(class AActor* Actor);
    class UMapGenComponent* GetRemnantMapGenComponentForActor(class AActor* Actor);
    int32 GetGameSeed();
    int32 GetEncodingForTimespan(FTimespan Timespan, int32 SigDigits);
    bool GetBaseZoneLinkByLabel(const class UObject* WorldContextObject, FString Label, FZoneLinkInfo& OutZoneLink);
    bool GetBaseZoneLink(const class UObject* WorldContextObject, FZoneLinkInfo& OutZoneLink);
    int32 GetBaseZoneID();
    class AZoneActor* GetBaseZoneActor(const class UObject* WorldContextObject);
    int32 EncodeHoursSinceRelease(int32 SigDigits);
    bool CanPlayerExitGame(const class UObject* WorldContextObject);
}; // Size: 0x28

class URemnantValidationComponent : public UActorComponent
{
    class UValidationTable* ValidationTable;                                          // 0x00A0 (size: 0x8)
    float ExceptionTimeOutSeconds;                                                    // 0x00A8 (size: 0x4)
    class URemnantValidationManager* ValidationManager;                               // 0x00B0 (size: 0x8)
    class AActor* LocalValidationPawn;                                                // 0x00B8 (size: 0x8)
    FCachedValidationInfo CachedInfo;                                                 // 0x00C0 (size: 0xD0)
    TMap<class FValidationSearchEntry, class FValidationRule> Rules;                  // 0x0190 (size: 0x50)
    TArray<FQueuedExceptionInfo> ExceptionQueue;                                      // 0x01E0 (size: 0x10)

    void ValidateTraits(class URemnantTraitsComponent* CachedTraits);
    void ValidateProgression(class URemnantProgressionComponent* CachedProgression);
    void ValidateInventory(class UInventoryComponent* CachedInventory);
    void OnItemInstanceDataUpdate();
    void ExceptionTimeOut();
    void AddTraitException(TSubclassOf<class UTrait> TraitBP, int32 LevelChange, bool bIsRemovingTrait);
    void AddSoftTraitException(TSoftClassPtr<UTrait> SoftTraitBP, int32 LevelChange, bool bIsRemovingTrait);
    void AddSoftItemException(TSoftClassPtr<AItem> SoftItemBP, int32 QuantityChange, int32 LevelChange);
    void AddProgressionException(int32 LevelChange, int32 ExperienceChange);
    void AddItemException(TSubclassOf<class AItem> ItemBP, int32 QuantityChange, int32 LevelChange);
    void AddEquipmentModException(int32 ModID, bool bIsEquipping);
    void AddCraftingRecipeExceptions(const FRecipeInfo& RecipeInfo, int32 UpgradeItemID);
}; // Size: 0x1F8

class URemnantValidationItemClass : public URemnantValidationItemEntry
{
    TSoftClassPtr<AItem> ItemClass;                                                   // 0x0050 (size: 0x30)

}; // Size: 0x80

class URemnantValidationItemEntry : public UValidationTableEntry
{
    EQuantityValidationType QuantityValidation;                                       // 0x0040 (size: 0x1)
    EQuantityValidationType LevelValidation;                                          // 0x0041 (size: 0x1)
    bool ValidateOverTimeOnly;                                                        // 0x0042 (size: 0x1)
    bool ValidateQuantityOverTime;                                                    // 0x0043 (size: 0x1)
    int32 MaxQuantityChangeOverTime;                                                  // 0x0044 (size: 0x4)
    int32 QuantityChangeTimeOutSeconds;                                               // 0x0048 (size: 0x4)

}; // Size: 0x50

class URemnantValidationItemType : public URemnantValidationItemEntry
{
    TSoftClassPtr<UItemType> ItemType;                                                // 0x0050 (size: 0x30)

}; // Size: 0x80

class URemnantValidationManager : public UActorComponent
{
    TArray<FQueuedExceptionInfo> QueuedExceptions;                                    // 0x00A0 (size: 0x10)

    void QueueSoftTraitException(TSoftClassPtr<UTrait> SoftTraitBP, int32 LevelChange, bool bIsRemovingTrait);
    void QueueSoftItemException(TSoftClassPtr<AItem> SoftItemBP, int32 QuantityChange, int32 LevelChange);
    void QueueProgressionException(int32 LevelChange, int32 ExperienceChange);
    class URemnantValidationManager* GetInstance(const class UObject* WorldContextObject);
    bool CanDoCheatValidation(class AActor* ValidatedActor);
}; // Size: 0xB0

class URemnantValidationProgressEntry : public UValidationTableEntry
{
    EQuantityValidationType ExperienceValidation;                                     // 0x0040 (size: 0x1)
    EQuantityValidationType LevelValidation;                                          // 0x0041 (size: 0x1)
    bool ValidateExperienceOverTime;                                                  // 0x0042 (size: 0x1)
    int32 MaxExperienceChangeOverTime;                                                // 0x0044 (size: 0x4)
    int32 ExperienceChangeTimeOutSeconds;                                             // 0x0048 (size: 0x4)

}; // Size: 0x50

class URemnantValidationTraitEntry : public UValidationTableEntry
{
    ETraitValidationType TraitValidation;                                             // 0x0040 (size: 0x1)
    EQuantityValidationType LevelValidation;                                          // 0x0041 (size: 0x1)
    TSoftClassPtr<UTrait> TraitClass;                                                 // 0x0048 (size: 0x30)

}; // Size: 0x78

class URemnantWeaponMaterialCustomization : public UActorCustomization
{
    TArray<FRemnantMaterialParam> MaterialChanges;                                    // 0x0040 (size: 0x10)

}; // Size: 0x50

class URemnantWeaponParticleCustomization : public UParticleCustomization
{
    bool bUpdatePowerChanged;                                                         // 0x00F0 (size: 0x1)
    bool bUpdateChargesChaged;                                                        // 0x00F1 (size: 0x1)

}; // Size: 0xF8

class USavedCharacter : public UObject
{
    int32 Level;                                                                      // 0x0028 (size: 0x4)
    int32 Age;                                                                        // 0x002C (size: 0x4)
    int32 TraitRank;                                                                  // 0x0030 (size: 0x4)
    TSoftClassPtr<URemnantArchetype> Archetype;                                       // 0x0038 (size: 0x30)
    TSoftClassPtr<URemnantArchetype> SecondaryArchetype;                              // 0x0068 (size: 0x30)
    bool HasInitializedArchetype;                                                     // 0x0098 (size: 0x1)
    bool bFinishedIntro;                                                              // 0x0099 (size: 0x1)
    bool bSkipIntro;                                                                  // 0x009A (size: 0x1)
    TArray<FActorCustomizationSlot> Customizations;                                   // 0x00A0 (size: 0x10)
    TArray<FSavedEquipmentVisual> EquipmentCustomizations;                            // 0x00B0 (size: 0x10)
    TArray<FActorCustomizationSlot> CachedLastValidCustomizations;                    // 0x00C0 (size: 0x10)
    TArray<FSavedEquipmentVisual> CachedLastValidEquipmentCustomizations;             // 0x00D0 (size: 0x10)
    EGender Gender;                                                                   // 0x00E0 (size: 0x1)
    ELastHostType HostType;                                                           // 0x00E1 (size: 0x1)
    int32 ID;                                                                         // 0x00E4 (size: 0x4)
    TArray<uint8> CharacterBlob;                                                      // 0x00E8 (size: 0x10)
    FPersistenceBlob CharacterData;                                                   // 0x00F8 (size: 0x10)
    int32 QuestDifficulty;                                                            // 0x0108 (size: 0x4)
    int32 InitialDifficulty;                                                          // 0x010C (size: 0x4)
    int32 PowerLevel;                                                                 // 0x0110 (size: 0x4)
    int32 ItemLevel;                                                                  // 0x0114 (size: 0x4)
    TArray<FName> Keys;                                                               // 0x0118 (size: 0x10)
    TMap<FName, int32> Counters;                                                      // 0x0128 (size: 0x50)
    FString Name;                                                                     // 0x0178 (size: 0x10)
    ERemnantCharacterType CharacterType;                                              // 0x0188 (size: 0x1)
    bool bDeceased;                                                                   // 0x0189 (size: 0x1)
    int32 BossCount;                                                                  // 0x018C (size: 0x4)
    bool bValidExit;                                                                  // 0x0190 (size: 0x1)
    int32 InvalidExitCount;                                                           // 0x0194 (size: 0x4)
    TArray<FAccountAwardInstance> ReceivedAwards;                                     // 0x0198 (size: 0x10)
    bool bHasHandledCurrencyAward;                                                    // 0x01A8 (size: 0x1)
    TArray<FEntitlementInstance> EntitledAwards;                                      // 0x01B0 (size: 0x10)
    bool bHasEntitledArchetype;                                                       // 0x01C0 (size: 0x1)
    int32 LastSavedTraitPoints;                                                       // 0x01C4 (size: 0x4)
    TArray<FLoadoutRecord> LoadoutRecords;                                            // 0x01C8 (size: 0x10)

    void SetSkipIntro(bool ShouldSkipIntro);
    void SetKey(FName Key);
    void SetCharacterType(ERemnantCharacterType NewCharacterType);
    void MarkValidExit();
    void IncrementCounter(FName Counter);
    bool HasRevokedEntitledArchetype(class URemnantSaveGameProfile* Profile);
    bool HasKey(FName Key);
    int32 GetCounter(FName Counter);
    void ConditionallyMarkEntitledArchetype(class URemnantSaveGameProfile* Profile, TSoftClassPtr<URemnantArchetype> NewArchetype);
    bool CheckForInvalidExit();
}; // Size: 0x1D8

class UShowLastEquipmentDecorator : public UShowEquipmentAbstractDecorator
{
}; // Size: 0x48

class USpawnTableAccountAward : public USpawnTableEntry
{
    TSoftClassPtr<UAccountAward> Award;                                               // 0x00C0 (size: 0x30)
    bool bHardcoreOnly;                                                               // 0x00F0 (size: 0x1)

}; // Size: 0xF8

class USpawnTableChallenge : public USpawnTableEntry
{
    FChallengeEvent Challenge;                                                        // 0x00C0 (size: 0x8)

}; // Size: 0xC8

class USpawnTableCharacterMod : public USpawnTableEntry
{
    TSubclassOf<class UActionBase> Modifier;                                          // 0x00C0 (size: 0x8)
    TSoftClassPtr<UActionBase> ModifierClass;                                         // 0x00C8 (size: 0x30)

}; // Size: 0xF8

class USpawnTableExperience : public USpawnTableEntry
{
    int32 ExperienceMin;                                                              // 0x00C0 (size: 0x4)
    int32 ExperienceMax;                                                              // 0x00C4 (size: 0x4)
    int32 ExperienceIncPerLevel;                                                      // 0x00C8 (size: 0x4)
    float ExperienceExpPerLevel;                                                      // 0x00CC (size: 0x4)

}; // Size: 0xD0

class USpawnTableSmartAmmo : public USpawnTableElement
{
    TArray<FSmartAmmo> AmmoTypes;                                                     // 0x00C0 (size: 0x10)
    int32 WeightedChanceForNoAmmo;                                                    // 0x00D0 (size: 0x4)
    int32 WeighteChanceWhenEmpty;                                                     // 0x00D4 (size: 0x4)
    int32 WeighteChanceQuarter;                                                       // 0x00D8 (size: 0x4)
    int32 WeighteChanceHalf;                                                          // 0x00DC (size: 0x4)
    int32 WeighteChanceThreeQuarters;                                                 // 0x00E0 (size: 0x4)
    int32 WeighteChanceLessThanFull;                                                  // 0x00E4 (size: 0x4)
    float AmmoProximityRadius;                                                        // 0x00E8 (size: 0x4)

}; // Size: 0xF0

class USpawnTableTrait : public USpawnTableEntry
{
    TSubclassOf<class UTrait> TraitBP;                                                // 0x00C0 (size: 0x8)
    TSoftClassPtr<UTrait> TraitClass;                                                 // 0x00C8 (size: 0x30)

}; // Size: 0xF8

class USpectatorTargetComponent : public UActorComponent
{
    FSpectatorTargetComponentOnNotifySpectatorTargetUnavail OnNotifySpectatorTargetUnavail; // 0x00A0 (size: 0x10)
    void SpectatorTargetUnavailDelegate(class USpectatorTargetComponent* SpectatorTarget);

    void OnSpectatorTargetUnavailable();
}; // Size: 0xB0

class USummonerComponent : public UActorComponent
{
    FSummonerComponentOnSummonActionEvent OnSummonActionEvent;                        // 0x00A0 (size: 0x10)
    void SummonerActionEvent(class AActor* Summon, FName EventName, class AActor* RelevantEventTarget);
    FSummonerComponentOnSummonAdded OnSummonAdded;                                    // 0x00B0 (size: 0x10)
    void SummonerEvent(class AActor* Summon);
    FSummonerComponentOnSummonRemoved OnSummonRemoved;                                // 0x00C0 (size: 0x10)
    void SummonerEvent(class AActor* Summon);

    void RemoveSummon(class AActor* Summon);
    void RegisterSummon(class AActor* Summon);
    void OnSummonEndPlay(class AActor* Summon, const TEnumAsByte<EEndPlayReason::Type> EndPlayReason);
    bool HasSummon(TSubclassOf<class AActor> SummonClass);
    TArray<class AActor*> GetSummonsOfType(TSubclassOf<class AActor> SummonClass);
    TArray<class AActor*> GetSummons();
    int32 GetNumSummonsOfType(TSubclassOf<class AActor> SummonClass);
    void BroadcastSummonActionEvent(class AActor* Summon, FName EventName, class AActor* RelevantEventTarget);
}; // Size: 0xE0

class UTacticalGraphComponent : public UActorComponent
{

    void Stop();
    bool MoveTo(TSubclassOf<class UTacticalGraphQueryParams> Params, float InAcceptanceRadius, bool InUpdateTacticalPoint, bool InNavigatePath, FName InBlackboardKey, FName InStatusKey);
    bool IsFollowingPath();
    int32 GetCurrentPathIndex();
    FTacticalGraphPath GetCurrentPath();
    bool FindPath(TSubclassOf<class UTacticalGraphQueryParams> Params, FTacticalGraphPath& OutPath);
}; // Size: 0xE0

class UTacticalGraphQueryParams : public UObject
{
    FPositionValue Destination;                                                       // 0x0028 (size: 0xC)
    FName TacticalPointTag;                                                           // 0x0034 (size: 0x8)
    float IdealDistance;                                                              // 0x003C (size: 0x4)
    float IdealDistancePreferenceScalar;                                              // 0x0040 (size: 0x4)
    bool bApplyRangeRestriction;                                                      // 0x0044 (size: 0x1)
    FFloatRange RangeRestriction;                                                     // 0x0048 (size: 0x10)

}; // Size: 0x58

class UTurretTargetSelector : public UAIDefaultTargetSelector
{
    TSubclassOf<class UItemType> WeaponType;                                          // 0x0040 (size: 0x8)
    float OptimalTargetRange;                                                         // 0x0048 (size: 0x4)
    float MaximumTargetRange;                                                         // 0x004C (size: 0x4)
    float PriorityOptimalTargetRange;                                                 // 0x0050 (size: 0x4)
    float PriorityMaximumTargetRange;                                                 // 0x0054 (size: 0x4)
    float MaximumRangePenalty;                                                        // 0x0058 (size: 0x4)
    float AimArcMin;                                                                  // 0x005C (size: 0x4)
    float AimArcMax;                                                                  // 0x0060 (size: 0x4)
    float OutOfArcPenalty;                                                            // 0x0064 (size: 0x4)
    FName PriorityTargetName;                                                         // 0x0068 (size: 0x8)
    float CurrentPriorityTargetBonus;                                                 // 0x0070 (size: 0x4)
    float PriorityTargetMaxBonusRange;                                                // 0x0074 (size: 0x4)
    float PriorityTargetNoBonusRange;                                                 // 0x0078 (size: 0x4)
    float PriorityTargetMaxProximityScalar;                                           // 0x007C (size: 0x4)

}; // Size: 0x80

class UTwitchIntegrationManager : public UActorComponent
{
    FTwitchIntegrationManagerOnTwitchError OnTwitchError;                             // 0x00A0 (size: 0x10)
    void TwitchErrorEvent(FText ErrorText);
    FTwitchIntegrationManagerOnTwitchConnectionEvent OnTwitchConnectionEvent;         // 0x00B0 (size: 0x10)
    void TwitchConnectionEvent(bool Connected);
    FTwitchActiveSessionDetails ActiveSessionDetails;                                 // 0x00C0 (size: 0x68)

    void StopTwitchIntegrationForReason(FText Reason);
    void RefreshConnectionDetails();
    void PopulateImagesOnServer();
    void OnStopTwitchIntegration(bool KeepAuthToken);
    void OnStartTwitchIntegration();
    void OnPawnChangedEvent();
    void OnLocalPlayerEquipmentChanged();
    bool IsLive();
    bool HasValidSession();
    bool HasValidJWT();
    class UTwitchIntegrationManager* GetTwitchIntegrationManager(class UObject* WorldContextObject);
    FTwitchActiveSessionDetails GetSessionDetails();
    void EncodeTexture(class UTexture2D* Texture, FString& OutEncodedString, int32& OutSizeX, int32& OutSizeY);
    void DecodeTexture(FString InEncodedString, const int32& InSizeX, const int32& InSizeY, class UTexture2D*& OutTexture);
    void BindToLocalControllerEvents(class APlayerState* Player);
}; // Size: 0x128

class UUtilityItemInstanceData : public UItemInstanceData
{
    uint8 Charges;                                                                    // 0x0050 (size: 0x1)
    float Cooldown;                                                                   // 0x0054 (size: 0x4)

}; // Size: 0x58

class UWorldResetUtil : public UObject
{

    bool IsWorldResetInProgress(const class UObject* WorldContextObject);
    uint8 GetWorldResetColorIndex();
}; // Size: 0x28

class UZoneDef : public UObject
{
    TArray<TSoftObjectPtr<UWorld>> MapTemplates;                                      // 0x0028 (size: 0x10)
    class UTileSet* TileSet;                                                          // 0x0038 (size: 0x8)
    TArray<FTileSpawnList> SpawnLists;                                                // 0x0040 (size: 0x10)
    TArray<FEncounterGroup> EncounterGroups;                                          // 0x0050 (size: 0x10)
    TSubclassOf<class UResourceDef> Resources;                                        // 0x0060 (size: 0x8)
    TArray<FZoneSkyBoxDef> SkyBoxes;                                                  // 0x0068 (size: 0x10)
    TArray<FMapGenAttribute> Attributes;                                              // 0x0078 (size: 0x10)

}; // Size: 0x88

class UZoneLinkComponent : public UActorComponent
{
    FName NameID;                                                                     // 0x00A0 (size: 0x8)
    EZoneLinkStatus Status;                                                           // 0x00A8 (size: 0x1)
    FZoneLinkComponentOnInitialized OnInitialized;                                    // 0x00B0 (size: 0x10)
    void ZoneVoidDelegate();
    bool AutoRegister;                                                                // 0x00C0 (size: 0x1)
    EZoneLinkType Type;                                                               // 0x00C1 (size: 0x1)
    FText Label;                                                                      // 0x00C8 (size: 0x18)
    FZoneLinkComponentOnBecomeRespawnZoneLink OnBecomeRespawnZoneLink;                // 0x00E0 (size: 0x10)
    void ZoneLinkActivateEvent(class AActor* Waypoint);
    FZoneLinkComponentOnActivatedZoneLink OnActivatedZoneLink;                        // 0x00F0 (size: 0x10)
    void ZoneLinkActivateEvent(class AActor* Waypoint);
    FZoneLinkComponentOnClearRespawnZoneLink OnClearRespawnZoneLink;                  // 0x0100 (size: 0x10)
    void ZoneLinkActivateEvent(class AActor* Waypoint);
    FZoneLinkComponentOnPlayerSpawned OnPlayerSpawned;                                // 0x0110 (size: 0x10)
    void ZoneLinkPlayerSpawnEvent(class ARemnantPlayerController* Player);
    float RequiredPlayerProximity;                                                    // 0x0120 (size: 0x4)
    bool bIsRespawnZoneLink;                                                          // 0x0124 (size: 0x1)
    bool bHasWaypointAccess;                                                          // 0x0125 (size: 0x1)

    void TravelToWaypoint(FName Context, const FName& LinkNameID);
    void TravelToDestinationZone(FName Context, bool Force, bool Instant);
    void SetLinkDisabled(bool Disabled);
    void OnZoneLoaded(class AZoneActor* NewZone);
    void OnRep_NameID();
    void OnRep_IsRespawnZoneLink();
    bool IsWaypoint();
    bool IsRespawnZoneLink();
    bool IsLinkDisabled();
    bool IsLinkActive();
    bool IsDestinationZoneLoaded();
    bool HasBeenUsed();
    EZoneLinkType GetType();
    class ASpawnPoint* GetSpawnPoint();
    FZoneLinkInfo GetLinkInfo();
    class AZoneActor* GetDestinationZone();
    TArray<FZoneLinkInfo> GetAccessibleWaypoints();
    void ActivateLink();
}; // Size: 0x128

class UZoneManager : public UActorComponent
{
    FZoneManagerOnManagedZoneLoaded OnManagedZoneLoaded;                              // 0x00A0 (size: 0x10)
    void ZoneManagerZoneChangeDelegate(class AZoneActor* Zone);
    FZoneManagerOnAllZonesUnloaded OnAllZonesUnloaded;                                // 0x00B0 (size: 0x10)
    void ZoneVoidDelegate();
    FZoneManagerOnAllRelevantZonesLoaded OnAllRelevantZonesLoaded;                    // 0x00C0 (size: 0x10)
    void ZoneVoidDelegate();
    TArray<class AZoneActor*> Zones;                                                  // 0x00D0 (size: 0x10)
    TArray<class AZoneRegion*> ZoneRegions;                                           // 0x00E0 (size: 0x10)
    TMap<class FName, class AZoneRegion*> ActiveZoneRegions;                          // 0x00F0 (size: 0x50)
    TMap<class FName, class AZoneRegion*> TempZoneRegions;                            // 0x0140 (size: 0x50)

    int32 UnlockAllWaypoints();
    class AZoneActor* GetZoneForActor(class AActor* Actor);
    class AZoneActor* GetZoneByNameID(const class UObject* WorldContextObject, const FName& NameID);
    class AZoneActor* GetZoneByID(const class UObject* WorldContextObject, int32 ID);
    class UZoneManager* GetInstance(const class UObject* WorldContextObject);
    FString GetBiomeForActor(class AActor* Actor);
    void DestroyZone(class AZoneActor* Zone);
}; // Size: 0x1A8

#endif
