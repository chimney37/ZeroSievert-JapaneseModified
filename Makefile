.PHONY: deploy generate-patch publish

# Configuration
STEAMCMD := /mnt/d/Modding/steamcmd/steamcmd.exe
STEAMCMD_USER :=
VDF_FILE := zerosievertmod.vdf
DEPLOYED_PATH := /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/Mods/JapaneseModified
DLC_JSON := /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/DLC/Underdogs/dlc.json
VANILLA_EN := /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/ZS_vanilla/languages/english
GAMEDATA := /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/ZS_vanilla/gamedata
VANILLA_JA := /mnt/d/SteamLibrary/steamapps/common/ZERO\ Sievert/ZS_vanilla/languages/japanese

generate-patch:
	diff -u $(VANILLA_JA)/japanese.csv ./japanese.csv > japanese.patch || true
	@echo "✓ Generated japanese.patch"

deploy: generate-patch
	cp japanese.csv meta.ini init.script rounded-mplus-1c-medium.ttf $(DEPLOYED_PATH)/
	@echo "✓ Deployed japanese.csv, meta.ini, init.script and font to local mod directory"
	python3 -I tools/dlc_strings.py $(DLC_JSON) build extra_strings.csv $(VANILLA_EN)/english.csv japanese.csv $(GAMEDATA)
	cp build/dlc_underdogs_en.csv build/dlc_underdogs_ja.csv $(DEPLOYED_PATH)/

publish: deploy
	@if [ -z "$(STEAMCMD_USER)" ]; then \
		echo "✗ Error: STEAMCMD_USER not specified. Usage: make publish STEAMCMD_USER=username"; \
		exit 1; \
	fi
	@if [ ! -f "$(STEAMCMD)" ]; then \
		echo "✗ Error: steamcmd not found at $(STEAMCMD)"; \
		exit 1; \
	fi
	@if [ ! -f "$(VDF_FILE)" ]; then \
		echo "✗ Error: $(VDF_FILE) not found"; \
		exit 1; \
	fi
	@echo "⚠️  Publishing to Steam Workshop..."
	@echo "Username: $(STEAMCMD_USER)"
	@echo "VDF: $(VDF_FILE)"
	@read -p "Press Enter to continue (Ctrl+C to cancel): " dummy
	"$(STEAMCMD)" +login $(STEAMCMD_USER) +workshop_build_item "$(VDF_FILE)" +quit
	@echo "✓ Published to Steam Workshop"
