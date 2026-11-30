# make_maize(): our SIMULATED version of the course's maize dataset.
# It follows the structure described in the course (two years, three regions, sex, soil,
# six plots per farmer, two varieties, compost yes/no, weeding types, yield).
# The region names other than Aynek, the numbers of farmers and EVERY effect are invented.
# To use the course's real data, replace this function with code that reads that file and
# gives a data frame with the same column names.

make_maize <- function(seed = 2026) {
  set.seed(seed)
  farmers <- data.frame(
    region = rep(c("Aynek", "Bora", "Cinda"), times = c(300, 250, 150))
  )
  farmers$farmer <- 1:nrow(farmers)
  p_female <- c(Aynek = 0.35, Bora = 0.45, Cinda = 0.50)
  farmers$sex <- ifelse(runif(nrow(farmers)) < p_female[farmers$region], "Female", "Male")
  farmers$farmer_effect <- rnorm(nrow(farmers), 0, 40)

  plots <- merge(farmers, data.frame(plot = 1:6))
  plots <- plots[rep(seq_len(nrow(plots)), times = 2), ]
  plots$year <- rep(c(2017, 2018), each = nrow(plots) / 2)
  plots <- plots[order(plots$farmer, plots$year, plots$plot), ]

  # the plot's soil and the practices stay the same across the two years
  key <- paste(plots$farmer, plots$plot)
  base <- plots[plots$year == 2017, ]
  p_poor <- ifelse(base$sex == "Female", 0.70, 0.30)
  base$soil    <- ifelse(runif(nrow(base)) < p_poor, "Poor", "Good")
  p_improved <- c(Aynek = 0.60, Bora = 0.35, Cinda = 0.15)
  base$variety <- ifelse(runif(nrow(base)) < p_improved[base$region], "Improved", "Traditional")
  base$compost <- ifelse(runif(nrow(base)) < 0.35, "Yes", "No")
  base$weeding <- sample(c("Once", "Twice", "Late"), nrow(base), replace = TRUE)
  idx <- match(key, paste(base$farmer, base$plot))
  plots$soil    <- base$soil[idx]
  plots$variety <- base$variety[idx]
  plots$compost <- base$compost[idx]
  plots$weeding <- base$weeding[idx]

  region_eff <- c(Aynek = 120, Bora = 0, Cinda = -80)
  plots$yield_kg <- 400 +
    region_eff[plots$region] +
    ifelse(plots$soil == "Poor", -110, 0) +
    ifelse(plots$compost == "Yes", ifelse(plots$soil == "Poor", 130, 60), 0) +
    ifelse(plots$variety == "Improved", 70, 0) +
    ifelse(plots$variety == "Improved" & plots$compost == "Yes", 40, 0) +
    c(Once = 0, Twice = 30, Late = -50)[plots$weeding] +
    ifelse(plots$year == 2018, -20, 0) +
    plots$farmer_effect +
    rnorm(nrow(plots), 0, 60)
  plots$yield_kg <- round(pmax(plots$yield_kg, 50))
  plots$farmer_effect <- NULL
  rownames(plots) <- NULL
  plots[, c("year", "farmer", "region", "sex", "plot", "soil", "variety", "compost", "weeding", "yield_kg")]
}
