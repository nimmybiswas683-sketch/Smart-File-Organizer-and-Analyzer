# ========================================================
# PROJECT: SMART FILE ORGANIZER AND ANALYZER WEBSITE
# FILE: analysis_script.R (Statistical Analysis & Plot Engine)
# ========================================================

# Check, validate and verify structural target plot generation directory environment
working_directory <- getwd()
target_plot_subsystem_path <- file.path(working_directory, "static", "plots")

if (!dir.exists(target_plot_subsystem_path)) {
    dir.create(target_plot_subsystem_path, recursive = TRUE)
}

# --------------------------------------------------------
# PLOT 1: GENERATE DISTRIBUTION CHART
# --------------------------------------------------------
distribution_output_file_path <- file.path(target_plot_subsystem_path, "distribution_chart.png")
png(filename = distribution_output_file_path, width = 800, height = 600, res = 100)

mock_data_payload_matrix <- c(45, 28, 12, 15)
category_labels_vector <- c("Documents", "Media Records", "Source Code", "System Binaries")
bar_rendering_colors <- c("#4e73df", "#1cc88a", "#36b9cc", "#f6c23e")

embedded_chart_metadata_title <- "Ingested File Extension Subsystem Type Metrics Breakdown"
adjusted_axis_y_label_string <- "Aggregated Metric Unit Counts Value"

barplot(
    mock_data_payload_matrix,
    names.arg = category_labels_vector,
    col = bar_rendering_colors,
    main = embedded_chart_metadata_title,
    ylab = adjusted_axis_y_label_string,
    border = "white",
    las = 1
)

grid(nx = NA, ny = NULL, col = "rgba(0,0,0,0.08)", lty = "solid")
dev.off()

# --------------------------------------------------------
# PLOT 2: GENERATE TIMELINE TRENDS CHART
# --------------------------------------------------------
timeline_output_file_path <- file.path(target_plot_subsystem_path, "timeline_trends.png")
png(filename = timeline_output_file_path, width = 800, height = 600, res = 100)

historical_time_series_sequence <- 1:10
observed_frequency_distribution <- c(5, 12, 18, 14, 25, 32, 40, 38, 48, 55)

plot(
    historical_time_series_sequence,
    observed_frequency_distribution,
    type = "b",
    col = "#e74a3b",
    lwd = 3,
    pch = 19,
    main = "File Volume Operational Ingestion Rate Timeline Analysis",
    xlab = "Temporal Transaction Monitoring Interval Bounds",
    ylab = "Logged Action Ingestion Cumulative Metrics",
    las = 1
)

grid(col = "rgba(0,0,0,0.08)", lty = "solid")
dev.off()

cat("Analytical Execution Pipeline Successfully Terminated. System charts updated cleanly.\n")