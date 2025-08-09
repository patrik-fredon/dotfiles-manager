#!/bin/bash

# Waybar backup script
# This script provides the interface for Waybar to interact with our Python backup manager

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# Function to show notification
show_notification() {
    if command -v notify-send &> /dev/null; then
        notify-send -u normal -t 5000 "Dotfiles Manager" "$1"
    fi
}

# Function to update waybar
update_waybar() {
    # This will trigger Waybar to refresh the module
    echo "{\"text\": \"$1\", \"tooltip\": \"$2\", \"class\": \"$3\"}"
}

# Main logic
case $1 in
    "backup")
        update_waybar "" "Running backup..." "working"
        if python3 "$PROJECT_DIR/main.py" backup; then
            show_notification "Dotfiles backup completed successfully!"
            update_waybar "" "Backup completed" "success"
        else
            show_notification "Dotfiles backup failed! Check logs for details."
            update_waybar "" "Backup failed" "error"
        fi
        ;;
    "github")
        update_waybar "" "Syncing with GitHub..." "working"
        if python3 "$PROJECT_DIR/main.py" github; then
            show_notification "GitHub sync completed successfully!"
            update_waybar "" "GitHub sync completed" "success"
        else
            show_notification "GitHub sync failed! Check logs for details."
            update_waybar "" "GitHub sync failed" "error"
        fi
        ;;
    "sync")
        update_waybar "" "Syncing dotfiles..." "working"
        if python3 "$PROJECT_DIR/main.py" sync; then
            show_notification "Dotfiles sync completed successfully!"
            update_waybar "" "Dotfiles sync completed" "success"
        else
            show_notification "Dotfiles sync failed! Check logs for details."
            update_waybar "" "Dotfiles sync failed" "error"
        fi
        ;;
    "all")
        update_waybar "" "Running all operations..." "working"
        if python3 "$PROJECT_DIR/main.py" all; then
            show_notification "All operations completed successfully!"
            update_waybar "" "All operations completed" "success"
        else
            show_notification "Operations failed! Check logs for details."
            update_waybar "" "Operations failed" "error"
        fi
        ;;
    *)
        # Default status for Waybar
        update_waybar "" "Dotfiles Manager\nClick to backup\nMiddle-click for GitHub\nRight-click to sync" "default"
        ;;
esac
