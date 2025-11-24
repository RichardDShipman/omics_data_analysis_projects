# app.R
# Richard Shipman
# 2021-07-30

#deploy
#rsconnect::deployApp('/Users/richardshipman/Downloads/RShinyApp')

# Libraries
library(shiny)
library(shinydashboard)
library(readr)
library(tidyverse)
library(ggplot2)
library(plotly)
library(dplyr)
library(DT)
library(data.table)
library(gt)
library(gtsummary)
library(glue)
library(rsconnect)

# Load dataset
data <- read.csv("DataADNIMERGE.csv", colClasses = c(
  RID = "numeric", SITE = "numeric", AGE = "numeric", EXAMDATE = "Date"
))

# Subset observations for baseline (VISCODE = "bl") and select the required variables
data <- data %>%
  filter(VISCODE == "bl") %>%
  select(ORIGPROT, DX.bl, AGE, PTGENDER, PTEDUCAT, APOE4, ABETA.bl, PTAU.bl, MMSE.bl)

# UI Section
ui <- dashboardPage(
  skin = "blue",
  
  # Dashboard Header
  dashboardHeader(title = "Richard Shipman's R Shiny App Omics", titleWidth = 350),
  
  # Dashboard Sidebar
  dashboardSidebar(
    width = 350,
    sidebarMenu(
      menuItem("Introduction", tabName = "introduction", icon = icon("info-circle")),
      menuItem("Static Table", tabName = "static_table", icon = icon("table")),
      menuItem("Reactive Table", tabName = "reactive_table", icon = icon("filter")),
      menuItem("Static Plot", tabName = "static_plot", icon = icon("chart-bar")),
      menuItem("Reactive Plot", tabName = "reactive_plot", icon = icon("chart-line"))
    )
  ),
  
  # Dashboard Body
  dashboardBody(
    tabItems(
      
      # Tab 1: Introduction
      tabItem(
        tabName = "introduction",
        div(includeMarkdown("Intro.md"), style = "text-align: justify;")
      ),
      
      # Tab 2: Static Table
      tabItem(
        tabName = "static_table",
        fluidRow(
          box(
            title = "Static Table: Table of Observations",
            status = "primary",
            solidHeader = TRUE,
            collapsible = TRUE,
            DTOutput("static_table"),
            width = 12
          )
        )
      ),
      
      # Tab 3: Reactive Table
      tabItem(
        tabName = "reactive_table",
        h2("Reactive Table with Filters"),
        fluidRow(
          box(
            title = "Filter Options",
            status = "warning",
            solidHeader = TRUE,
            numericInput(
              "prop",
              label = "Select Proportion of Individuals:",
              min = 0.4,
              max = 0.8,
              value = 0.4,
              step = 0.1
            ),
            width = 3
          ),
          box(
            title = "Filtered Descriptive Table",
            status = "primary",
            solidHeader = TRUE,
            collapsible = TRUE,
            gt_output("filtered_table"),
            width = 9
          )
        )
      ),
      
      # Tab 4: Static Plot
      tabItem(
        tabName = "static_plot",
        fluidRow(
          box(
            title = "Static Boxplot: Histogram of Age",
            status = "info",
            solidHeader = TRUE,
            collapsible = TRUE,
            plotlyOutput("static_plot"),
            width = 12
          )
        )
      ),
      
      # Tab 5: Reactive Plot
      tabItem(
        tabName = "reactive_plot",
        fluidRow(
          box(
            title = "Reactive Boxplot",
            status = "info",
            solidHeader = TRUE,
            collapsible = TRUE,
            selectInput(
              "variable",
              label = "Select Categorical Variable:",
              choices = c("PTEDUCAT", "PTGENDER", "DX.bl"),
              selected = "static_table"
            ),
            width = 3
          ),
          box(
            title = "Dynamic Boxplot",
            status = "primary",
            solidHeader = TRUE,
            collapsible = TRUE,
            plotlyOutput("reactive_plot"),
            width = 9
          )
        )
      )
    )
  )
)

# Server Section
server <- function(input, output) {
  
  # Static Table
  output$static_table <- renderDT({
    datatable(
      data,
      options = list(pageLength = 10),
      filter = "top"
    )
  })
  
  # Reactive Table
  filtered_data <- reactive({
    sample_size <- round(nrow(data) * input$prop)
    data[sample(1:nrow(data), sample_size), ]
  })
  
  output$filtered_table <- render_gt({
    tbl_summary(filtered_data()) %>%
      as_gt() %>%
      tab_header(
        title = md(glue("**Table 2: Patient Characteristics ({input$prop * 100}% Sample)**"))
      )
  })
  
  # Static Plot: Histogram of Age
  output$static_plot <- renderPlotly({
    p1 <- ggplot(data, aes(x = AGE)) +
      geom_histogram(binwidth = 5, fill = "lightblue", color = "black")
    ggplotly(p1)  
  })
  
  # Reactive Plot: Boxplot of input$var by AGE
  output$reactive_plot <- renderPlotly({
    p2<-ggplot(data, aes_string(x = input$variable, 
                                y = "AGE", 
                                fill = input$variable)) +
      geom_boxplot(outlier.color = "red", outlier.shape = 8) 
    ggplotly(p2)
  })
}

# Run the App
shinyApp(ui, server)
