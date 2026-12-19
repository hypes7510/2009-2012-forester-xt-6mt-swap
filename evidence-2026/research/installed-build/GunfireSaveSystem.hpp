#ifndef UE4SS_SDK_GunfireSaveSystem_HPP
#define UE4SS_SDK_GunfireSaveSystem_HPP

#include "GunfireSaveSystem_enums.hpp"

struct FPersistenceBlob
{
}; // Size: 0x10

struct FPersistenceKey
{
    FName ContainerKey;                                                               // 0x0000 (size: 0x8)
    uint64 PersistentID;                                                              // 0x0008 (size: 0x8)

}; // Size: 0x10

struct FPersistentReference
{
    FPersistenceKey Key;                                                              // 0x0000 (size: 0x10)
    class AActor* CachedActor;                                                        // 0x0010 (size: 0x8)

}; // Size: 0x18

struct FSaveGameAchievementProgress
{
    FName AchievementId;                                                              // 0x0000 (size: 0x8)
    int32 Value;                                                                      // 0x0008 (size: 0x4)

}; // Size: 0x14

struct FSaveGameUserSetting
{
    FString Key;                                                                      // 0x0000 (size: 0x10)
    FString Value;                                                                    // 0x0010 (size: 0x10)

}; // Size: 0x20

class ALevelScriptActorGunfire : public ALevelScriptActor
{
    uint64 UniqueIDGenerator;                                                         // 0x0298 (size: 0x8)

}; // Size: 0x2A0

class UCommitSaveWithResultCallbackProxy : public UPersistenceCallbackProxy
{
    FCommitSaveWithResultCallbackProxyOnSuccess OnSuccess;                            // 0x0038 (size: 0x10)
    void BlueprintCommitSaveResultDelegate(EPersistenceSaveResult Result);
    FCommitSaveWithResultCallbackProxyOnFailure OnFailure;                            // 0x0048 (size: 0x10)
    void BlueprintCommitSaveResultDelegate(EPersistenceSaveResult Result);

    class UCommitSaveWithResultCallbackProxy* CommitSaveWithResult(class UObject* WorldContextObject, FString Reason);
}; // Size: 0x68

class UDeleteProfileSaveCallbackProxy : public UPersistenceCallbackProxy
{
    FDeleteProfileSaveCallbackProxyOnSuccess OnSuccess;                               // 0x0038 (size: 0x10)
    void BlueprintSaveNoRetDelegate();
    FDeleteProfileSaveCallbackProxyOnFailure OnFailure;                               // 0x0048 (size: 0x10)
    void BlueprintSaveNoRetDelegate();

    class UDeleteProfileSaveCallbackProxy* DeleteProfileSave(class UObject* WorldContextObject);
}; // Size: 0x58

class UDeleteSaveCallbackProxy : public UPersistenceCallbackProxy
{
    FDeleteSaveCallbackProxyOnSuccess OnSuccess;                                      // 0x0038 (size: 0x10)
    void BlueprintSaveNoRetDelegate();
    FDeleteSaveCallbackProxyOnFailure OnFailure;                                      // 0x0048 (size: 0x10)
    void BlueprintSaveNoRetDelegate();

    class UDeleteSaveCallbackProxy* DeleteSave(class UObject* WorldContextObject, int32 Slot);
}; // Size: 0x60

class UGunfireSaveSystemSettings : public UDeveloperSettings
{
    TSoftClassPtr<USaveGameWorld> SaveGameClass;                                      // 0x0038 (size: 0x30)
    TSoftClassPtr<USaveGameProfile> SaveProfileClass;                                 // 0x0068 (size: 0x30)

}; // Size: 0x98

class UHasProfileBackupCallbackProxy : public UPersistenceCallbackProxy
{
    FHasProfileBackupCallbackProxyHasBackup HasBackup;                                // 0x0038 (size: 0x10)
    void BlueprintSaveNoRetDelegate();
    FHasProfileBackupCallbackProxyNoBackup NoBackup;                                  // 0x0048 (size: 0x10)
    void BlueprintSaveNoRetDelegate();

    class UHasProfileBackupCallbackProxy* HasProfileBackup(class UObject* WorldContextObject);
}; // Size: 0x58

class UHasSaveCallbackProxy : public UPersistenceCallbackProxy
{
    FHasSaveCallbackProxyOnComplete OnComplete;                                       // 0x0038 (size: 0x10)
    void BlueprintHasSaveResultDelegate(EPersistenceHasResult Result);

    class UHasSaveCallbackProxy* HasSave(class UObject* WorldContextObject, int32 Slot);
}; // Size: 0x50

class UHasSlotBackupCallbackProxy : public UPersistenceCallbackProxy
{
    FHasSlotBackupCallbackProxyHasBackup HasBackup;                                   // 0x0038 (size: 0x10)
    void BlueprintSaveNoRetDelegate();
    FHasSlotBackupCallbackProxyNoBackup NoBackup;                                     // 0x0048 (size: 0x10)
    void BlueprintSaveNoRetDelegate();

    class UHasSlotBackupCallbackProxy* HasSlotBackup(class UObject* WorldContextObject, int32 Slot);
}; // Size: 0x60

class ULoadProfileSaveCallbackProxy : public UPersistenceCallbackProxy
{
    FLoadProfileSaveCallbackProxyOnSuccess OnSuccess;                                 // 0x0038 (size: 0x10)
    void BlueprintLoadProfileSaveResultDelegate(EPersistenceLoadResult Result, class USaveGame* ProfileSave);
    FLoadProfileSaveCallbackProxyOnFailure OnFailure;                                 // 0x0048 (size: 0x10)
    void BlueprintLoadProfileSaveResultDelegate(EPersistenceLoadResult Result, class USaveGame* ProfileSave);

    class ULoadProfileSaveCallbackProxy* LoadProfileSave(class UObject* WorldContextObject);
}; // Size: 0x58

class ULoadSaveCallbackProxy : public UPersistenceCallbackProxy
{
    FLoadSaveCallbackProxyOnSuccess OnSuccess;                                        // 0x0038 (size: 0x10)
    void BlueprintLoadSaveResultDelegate(EPersistenceLoadResult Result, class USaveGameWorld* SaveGame, int32 Slot);
    FLoadSaveCallbackProxyOnFailure OnFailure;                                        // 0x0048 (size: 0x10)
    void BlueprintLoadSaveResultDelegate(EPersistenceLoadResult Result, class USaveGameWorld* SaveGame, int32 Slot);

    class ULoadSaveCallbackProxy* LoadSave(class UObject* WorldContextObject, int32 Slot);
}; // Size: 0x60

class UPersistenceBlueprintFunctionLibrary : public UBlueprintFunctionLibrary
{

    void SetReference(FPersistentReference& Reference, class AActor* InActor);
    void SetDisableCommit(const class UObject* WorldContextObject, bool DisableCommit);
    class AActor* GetReference(const class UObject* WorldContextObject, FPersistentReference& Reference);
    class USaveGameProfile* GetProfileSave(const class UObject* WorldContextObject);
    class UPersistenceManager* GetPersistenceManager(const class UObject* WorldContextObject);
    class USaveGameWorld* GetCurrentSave(const class UObject* WorldContextObject);
    void CopyReference(const FPersistentReference& From, FPersistentReference& To);
    void CommitSave(const class UObject* WorldContextObject, const FString Reason);
    void ClearReference(FPersistentReference& Reference);
    void ClearAllCommitLocks(const class UObject* WorldContextObject);
}; // Size: 0x28

class UPersistenceCallbackProxy : public UBlueprintAsyncActionBase
{
    class UPersistenceManager* PersistenceManager;                                    // 0x0030 (size: 0x8)

}; // Size: 0x38

class UPersistenceComponent : public UActorComponent
{
    uint64 UniqueId;                                                                  // 0x00A0 (size: 0x8)
    FName SaveKey;                                                                    // 0x00A8 (size: 0x8)
    bool HasModifiedSaveValues;                                                       // 0x00B0 (size: 0x1)
    bool PersistTransform;                                                            // 0x00B4 (size: 0x1)
    bool PersistDestroyed;                                                            // 0x00B5 (size: 0x1)

}; // Size: 0xB8

class UPersistenceContainer : public UObject
{
    FName Key;                                                                        // 0x0028 (size: 0x8)
    FPersistenceBlob Blob;                                                            // 0x0030 (size: 0x10)

}; // Size: 0x80

class UPersistenceManager : public UGameInstanceSubsystem
{
    FPersistenceManagerOnBackgroundWorkBegin OnBackgroundWorkBegin;                   // 0x00C8 (size: 0x10)
    void BackgroundWork();
    FPersistenceManagerOnBackgroundWorkEnd OnBackgroundWorkEnd;                       // 0x00D8 (size: 0x10)
    void BackgroundWork();
    class USaveGameWorld* CurrentData;                                                // 0x00F8 (size: 0x8)
    class USaveGameProfile* UserProfile;                                              // 0x0100 (size: 0x8)
    TMap<class ULevel*, class FName> LoadedLevels;                                    // 0x0108 (size: 0x50)
    TArray<class ULevel*> CachedUnloads;                                              // 0x01B0 (size: 0x10)
    TArray<class ULevel*> CachedLoads;                                                // 0x01C0 (size: 0x10)
    TArray<class UObject*> CommitLockObjects;                                         // 0x01D0 (size: 0x10)

}; // Size: 0x2B0

class UPersistenceSettings : public UObject
{
    bool AllowEditorSaving;                                                           // 0x0028 (size: 0x1)
    bool AutomaticallyCreateSave;                                                     // 0x0029 (size: 0x1)

}; // Size: 0x30

class UReadSaveCallbackProxy : public UPersistenceCallbackProxy
{
    FReadSaveCallbackProxyOnSuccess OnSuccess;                                        // 0x0038 (size: 0x10)
    void BlueprintLoadSaveResultDelegate(EPersistenceLoadResult Result, class USaveGameWorld* SaveGame, int32 Slot);
    FReadSaveCallbackProxyOnFailure OnFailure;                                        // 0x0048 (size: 0x10)
    void BlueprintLoadSaveResultDelegate(EPersistenceLoadResult Result, class USaveGameWorld* SaveGame, int32 Slot);

    class UReadSaveCallbackProxy* ReadSave(class UObject* WorldContextObject, int32 Slot);
}; // Size: 0x60

class URestoreProfileBackupCallbackProxy : public UPersistenceCallbackProxy
{
    FRestoreProfileBackupCallbackProxyOnSuccess OnSuccess;                            // 0x0038 (size: 0x10)
    void BlueprintSaveNoRetDelegate();
    FRestoreProfileBackupCallbackProxyOnFailure OnFailure;                            // 0x0048 (size: 0x10)
    void BlueprintSaveNoRetDelegate();

    class URestoreProfileBackupCallbackProxy* RestoreProfileBackup(class UObject* WorldContextObject);
}; // Size: 0x58

class URestoreSlotBackupCallbackProxy : public UPersistenceCallbackProxy
{
    FRestoreSlotBackupCallbackProxyOnSuccess OnSuccess;                               // 0x0038 (size: 0x10)
    void BlueprintSaveNoRetDelegate();
    FRestoreSlotBackupCallbackProxyOnFailure OnFailure;                               // 0x0048 (size: 0x10)
    void BlueprintSaveNoRetDelegate();

    class URestoreSlotBackupCallbackProxy* RestoreSlotBackup(class UObject* WorldContextObject, int32 Slot);
}; // Size: 0x60

class USaveGamePersistence : public USaveGame
{

    void PreCommit(class UPersistenceManager* PersistenceManager);
}; // Size: 0x28

class USaveGameProfile : public USaveGamePersistence
{
    TArray<FSaveGameUserSetting> UserSettings;                                        // 0x0028 (size: 0x10)
    TArray<FSaveGameAchievementProgress> AchievementProgress;                         // 0x0038 (size: 0x10)

}; // Size: 0x48

class USaveGameWorld : public USaveGamePersistence
{
    bool RequiresFullGame;                                                            // 0x0028 (size: 0x1)
    uint64 UniqueIDGenerator;                                                         // 0x0030 (size: 0x8)
    TArray<class UPersistenceContainer*> Containers;                                  // 0x0038 (size: 0x10)

}; // Size: 0x48

#endif
