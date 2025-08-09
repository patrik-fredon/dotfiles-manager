# Dotfiles Manager by Fredon

A comprehensive backup and sync solution for dotfiles on Arch Linux with Hyprland.

## Features

- Backup dotfiles with 7z compression
- GitHub integration for version control
- Dotfiles synchronization with GNU Stow
- Waybar integration for easy access
- Logging and error handling

## Installation

1. Clone this repository:

   ```bash
   git clone <repository-url> ~/dotfiles-manager
   cd ~/dotfiles-manager
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Update the configuration in `config/config.yaml` to match your setup.

4. Make the main script executable:
5. ```bash
   chmod +x main.py
   chmod +x scripts/waybar_backup.sh
   ```

## Waybar Integration

1. Add the module configuration to your Waybar config file (`~/.config/waybar/config`).

2. Add the CSS styles to your Waybar style file (`~/.config/waybar/style.css`).

3. Restart Waybar to see the new module.

## Usage

### Command Line

```bash
# Run backup only
./main.py backup

# Sync with GitHub only
./main.py github

# Sync dotfiles with stow only
./main.py sync

# Run all operations
./main.py all
```

### Waybar

- Left-click: Run backup
- Middle-click: Sync with GitHub
- Right-click: Sync dotfiles with stow

## Configuration

Edit `config/config.yaml` to match your setup:

- `backup.source_dir`: Path to your dotfiles directory
- `backup.backup_dir`: Path where backups should be stored
- `backup.max_archives`: Maximum number of archives to keep
- `github.repo_path`: Path to your dotfiles git repository
- `sync.stow_source`: Path to your stow source directory
- `logging.log_file`: Path to the log file

## Requirements

- Python 3.7+
- 7z (p7zip)
- pea (for secure file wiping)
- stow
- Git
- libnotify (for notifications)

````

## 9. Packaging for Easy Distribution

To make this project easier to manage and distribute, create a simple installation script `install.sh`:

```bash
#!/bin/bash

# Installation script for dotfiles manager

# Check if running as root (not recommended)
if [ "$EUID" -eq 0 ]; then
    echo "Please don't run as root"
    exit 1
fi

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Make scripts executable
echo "Setting executable permissions..."
chmod +x main.py
chmod +x scripts/waybar_backup.sh

# Create logs directory
mkdir -p logs

echo "Installation complete!"
echo ""
echo "Next steps:"
echo "1. Update config/config.yaml with your paths"
echo "2. Add the module to your Waybar configuration"
echo "3. Add the CSS styles to your Waybar style file"
echo "4. Restart Waybar"
````

Make it executable:

```bash
chmod +x install.sh
```

## Summary

This implementation provides:

1. **Modular Python Project Structure**: Clean separation of concerns with dedicated modules for backup, GitHub, and sync operations.

2. **7z Backup System**: Implements your exact backup commands with versioning (keeps last 5 archives).

3. **GitHub Integration**: Automates git add, commit, and push operations with timestamped commit messages.

4. **Dotfiles Sync**: Uses stow to manage dotfiles with proper error handling.

5. **Waybar Integration**: Custom Waybar module with visual feedback and different actions for mouse clicks.

6. **Logging**: Comprehensive logging with rotation to prevent log files from growing too large.

7. **Configuration**: YAML-based configuration for easy customization.

8. **Error Handling**: Proper error handling and user notifications.

To use this system:

1. Place all files in the `dotfiles-manager` directory
2. Run `./install.sh` to set up the environment
3. Modify `config/config.yaml` with your paths
4. Add the module to your Waybar configuration
5. Restart Waybar

The Waybar module will show a file icon () by default. Left-clicking will run backups, middle-clicking will sync with GitHub, and right-clicking will sync dotfiles with stow. Visual feedback is provided during operations, and notifications will appear upon completion.

### @2025 by FredonBytes

### Where Code Meets Innovation
