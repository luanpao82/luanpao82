# Fix for R package installation failure:
#   "problem copying systemfonts.dll: Permission denied"
#
# Root cause: The systemfonts DLL is locked by another R session or RStudio,
# preventing the 00LOCK mechanism from replacing it during package updates.
#
# INSTRUCTIONS: Close ALL other R sessions and RStudio windows, then run
# this script in a fresh R session.

# Step 1: Remove stale lock directories
lock_dir <- file.path(.libPaths()[1], "00LOCK")
if (dir.exists(lock_dir)) {
  message("Removing stale lock directory: ", lock_dir)
  unlink(lock_dir, recursive = TRUE)
}

lock_dir2 <- file.path(.libPaths()[1], "00LOCK-systemfonts")
if (dir.exists(lock_dir2)) {
  message("Removing stale lock directory: ", lock_dir2)
  unlink(lock_dir2, recursive = TRUE)
}

# Step 2: Reinstall systemfonts (the dependency that failed), then flextable
message("Installing systemfonts...")
install.packages("systemfonts", type = "binary", INSTALL_opts = "--no-lock")

message("Installing flextable...")
install.packages("flextable", type = "binary")

message("Done. Verifying installation...")
library(flextable)
message("flextable loaded successfully!")
