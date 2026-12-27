# THC: Design Challenge

The customer wants to revamp fully its current analytical approach and has asked Astrafy to design a potential solution. The end goal is to serve BI dashboards for various departments as well as to develop ML models for recommendations and predictions.

The customer has the following requirements:

- Google Cloud as the hosting platform
- Open-source technologies as much as possible
- High focus on GitOps and DataOps

## Architecture

```mermaid
flowchart TD
    AF["Airflow <br> Orchestration"]
    SRC["Source Systems"]
    AB["Airbyte <br> Extract & Load"]
    DBT["dbt <br> Transform"]

    AF -.-> AB
    AF -.-> DBT

    SRC --> AB

    subgraph BQ["BigQuery <br> Data Warehouse"]
        RAW[("RAW")]
        STG[("STAGING")]
        INT[("INTERMEDIATE")]
        MART[("DATA MARTS")]
        FEAT[("ML FEATURES")]

        RAW --> STG --> INT
        INT --> MART
        INT --> FEAT
    end

    AB --> RAW
    DBT -.-> BQ

    MART --> BI["Business Intelligence <br> Metabase"]
    FEAT --> ML["Machine Learning <br> Vertex AI"]

    class AF purple
    class AB,RAW blue
    class DBT orange
    class MART,FEAT green
```

## GitOps

```mermaid
flowchart TD
    CODE["GitHub <br> data-pipelines"]
    CI["GitHub Actions<br/>Test & Build"]
    REG["Artifact Registry"]

    CODE --> CI --> REG

    subgraph PLATFORM["GitHub · data-platform"]
        DEV["dev/"]
        PROD["prod/"]
        DEV -->|promotion PR| PROD
    end

    CI -->|PR| DEV

    PLATFORM --> TF["Terraform"]
    PLATFORM --> ARGO["Argo CD"]

    TF --> GCP["GCP · Infraestructura"]
    ARGO --> K8S["GKE · Airbyte + Airflow"]
    REG --> K8S

    class CI,TF purple
    class ARGO orange
    class DEV blue
    class PROD green
```

## DataOps

```mermaid
flowchart TD
    PR["Pull Request"]
    CI["CI <br> Unit & Integration Tests"]
    DEPLOY["Deploy Pipeline"]

    PR --> CI -->|Passed| DEPLOY

    subgraph BQ["BigQuery <br> Data Quality"]
        RAW[("RAW")]
        VAL["dbt <br> Validation"]
        STG[("STAGING")]
        Q[("QUARANTINE")]
        DQ["dbt-expectations"]
        GATE{"Quality Gate"}

        RAW --> VAL
        VAL -->|Valid| STG
        VAL -->|Invalid| Q
        Q -->GATE

        STG --> DQ --> GATE
        GATE -->|Passed| PUB[("MARTS / FEATURES")]
        GATE -->|Warning| PUB[("MARTS / FEATURES")]
    end

    DEPLOY --> RAW
    GATE -->|Failed| BLOCK["Block Publication"]
    GATE -->|Warning| ALERT["Alert"]
    BLOCK --> ALERT

    class PR,CI purple
    class VAL,DQ orange
    class Q,ALERT,BLOCK red
    class PUB green
```

## Agent Skills

- **`drawio`** — Converts Mermaid diagrams into editable draw.io files with technology icons and exports them for the report.
- **`quarto-authoring`** — Helps structure the proposal, embed diagrams, and render the final PDF with Quarto.

## License

MIT
