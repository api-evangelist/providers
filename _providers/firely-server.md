---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Firely Agentic Access
  operation_count: 3
  slug: firely-server-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Every Firely Server (formerly Vonk) instance exposes the standard HL7 FHIR REST API contract — type-level and instance-level CRUD, search, history, batch/transaction, capability statement (/metadata),
  name: Firely Server FHIR REST API
  slug: firely-server-fhir-rest-api
- baseURL: https://packages.simplifier.net/
  baseurl_source: declared
  conformant_ops: 1
  description: The Catalog API from Firely — 1 operation(s) for catalog.
  name: Firely Catalog API
  slug: firely-server-catalog-api
- baseURL: https://packages.simplifier.net/
  baseurl_source: declared
  description: The Simplifier.net FHIR Package API API from Firely — 2 operation(s) for simplifier.net fhir package api.
  name: Firely Simplifier.net FHIR Package API
  slug: firely-server-simplifier-net-fhir-package-api-api
artifact_total: 34
collections:
- collection_type: open
  name: Simplifier.net FHIR Package Catalog API
  slug: open-firely-server-catalog-api
- collection_type: open
  name: Simplifier.net FHIR Package Catalog Simplifier.net FHIR Package API API
  slug: open-firely-server-simplifier-net-fhir-package-api-api
- collection_type: open
  name: Simplifier.net FHIR Package API
  slug: open-simplifier-package-api
common:
- group: agent
  href: https://artifacts.apis.io/firely-server/agentic-access/firely-server-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firely-server-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/firely-server/security/firely-server-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firely-server-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fire.ly
- group: start
  title: ''
  type: Portal
  url: https://docs.fire.ly
- group: docs
  title: Firely Server Documentation
  type: Documentation
  url: https://docs.fire.ly/projects/Firely-Server/
- group: docs
  title: Firely .NET SDK Documentation
  type: Documentation
  url: https://docs.fire.ly/projects/Firely-NET-SDK/
- group: docs
  title: Simplifier Documentation
  type: Documentation
  url: https://docs.fire.ly/projects/Simplifier/
- group: docs
  title: Forge Documentation
  type: Documentation
  url: https://docs.fire.ly/projects/Forge/
- group: docs
  title: Firely Terminal Documentation
  type: Documentation
  url: https://docs.fire.ly/projects/Firely-Terminal/
- group: other
  title: Firely Server (Vonk)
  type: Product
  url: https://fire.ly/firely-server/
- group: other
  title: Firely .NET SDK
  type: Product
  url: https://fire.ly/products/firely-net-sdk/
- group: other
  title: Simplifier.net
  type: Product
  url: https://fire.ly/products/simplifier-net/
- group: other
  title: Forge
  type: Product
  url: https://fire.ly/forge/
- group: other
  title: Firely Terminal
  type: Product
  url: https://fire.ly/products/firely-terminal/
- group: other
  title: Firely Auth
  type: Product
  url: https://fire.ly/products/firely-auth/
- group: other
  title: FHIR Facade
  type: Product
  url: https://fire.ly/products/fhir-facade/
- group: other
  title: Firely Server Ingest
  type: Product
  url: https://fire.ly/products/firely-server-ingest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FirelyTeam
- group: build
  title: Firely .NET SDK (C#)
  type: SDKs
  url: https://github.com/FirelyTeam/firely-net-sdk
- group: build
  title: Firely CQL SDK
  type: SDKs
  url: https://github.com/FirelyTeam/firely-cql-sdk
- group: build
  title: Spark FHIR Server (open source)
  type: Tools
  url: https://github.com/FirelyTeam/spark
- group: build
  title: Firely Validator API
  type: Tools
  url: https://github.com/FirelyTeam/firely-validator-api
- group: build
  title: Firely FHIR Packages library
  type: Tools
  url: https://github.com/FirelyTeam/Firely.Fhir.Packages
- group: build
  title: Fhir.Metrics (UCUM)
  type: Tools
  url: https://github.com/FirelyTeam/Fhir.Metrics
- group: build
  title: Firely Terminal GitHub Action
  type: Tools
  url: https://github.com/FirelyTeam/firely-terminal-pipeline
- group: other
  title: Firely Helm Charts
  type: HelmChart
  url: https://github.com/FirelyTeam/Helm.Charts
- group: other
  title: Vonk Helm Charts
  type: HelmChart
  url: https://github.com/FirelyTeam/Vonk.Helm.Charts
- group: build
  title: Firely Server PubSub sample
  type: CodeExamples
  url: https://github.com/FirelyTeam/firely-pubsub-sample
- group: build
  title: FHIR Starters example projects
  type: CodeExamples
  url: https://github.com/FirelyTeam/fhirstarters
- group: build
  title: Vonk Facade Starter
  type: CodeExamples
  url: https://github.com/FirelyTeam/Vonk.Facade.Starter
- group: build
  title: Vonk Facade Relational base
  type: CodeExamples
  url: https://github.com/FirelyTeam/Vonk.Facade.Relational
- group: build
  title: Firely FHIR Validation Demo
  type: CodeExamples
  url: https://github.com/FirelyTeam/Firely.Fhir.ValidationDemo
- group: build
  title: ACME FSH IG Example
  type: CodeExamples
  url: https://github.com/FirelyTeam/ACME-FSH-IG-Example
- group: build
  title: ACME FSH Example
  type: CodeExamples
  url: https://github.com/FirelyTeam/ACME-FSH-Example
- group: build
  title: Vonk $document operation plugin
  type: Plugin
  url: https://github.com/FirelyTeam/Vonk.Plugin.DocumentOperation
- group: build
  title: Vonk plugin template
  type: Plugin
  url: https://github.com/FirelyTeam/Vonk.Plugin.ExampleOperation
- group: build
  title: R on FHIR
  type: SDKs
  url: https://github.com/FirelyTeam/RonFHIR
- group: build
  title: Wind.Tunnel FHIR server performance testing
  type: Tools
  url: https://github.com/FirelyTeam/Wind.Tunnel
- group: build
  title: Firely Browser Extension
  type: Tools
  url: https://github.com/FirelyTeam/firely-browser-extension
- group: build
  title: FHIR code generation tools
  type: Tools
  url: https://github.com/FirelyTeam/fhir-codegen
- group: build
  title: HL7 FHIR Validation (Legacy)
  type: Tools
  url: https://github.com/FirelyTeam/Hl7.Fhir.Validation.Legacy
- group: other
  title: FHIR Specification Template Repository
  type: Template
  url: https://github.com/FirelyTeam/fhir-specification-template-repository
- group: docs
  title: Firely Documentation Source
  type: Documentation
  url: https://github.com/FirelyTeam/firely-docs
- group: agent
  title: Firely Agent Skills
  type: Skills
  url: https://github.com/FirelyTeam/skills
- group: start
  title: Simplifier.net FHIR Registry
  type: Registry
  url: https://simplifier.net
- group: other
  title: HL7 FHIR Specification (co-developed)
  type: Standards
  url: https://hl7.org/fhir/
- group: commercial
  title: Firely Server pricing (contact sales)
  type: Pricing
  url: https://fire.ly/firely-server/
- group: start
  title: Simplifier.net Sign Up
  type: Signup
  url: https://simplifier.net/login
- group: learn
  title: ''
  type: Training
  url: https://fire.ly/training/
- group: other
  title: ''
  type: Consulting
  url: https://fire.ly/services/
- group: company
  title: ''
  type: Blog
  url: https://fire.ly/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/firely/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FirelyTeam
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/Firely
- group: operate
  title: ''
  type: Contact
  url: https://fire.ly/contact/
- group: other
  title: ''
  type: Customers
  url: https://fire.ly/customers/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/firelyteam/skills
created: '2026-05-25'
description: Firely is an Amsterdam-based health IT company and one of the original co-developers of the HL7 FHIR (Fast Healthcare Interoperability Resources) specification. Co-founded by Ewout Kramer and Martijn Harthoorn (both long-time HL7 FHIR core team members), Firely builds the canonical FHIR toolchain used by payers, providers, health authorities, and digital health vendors worldwide. The Firely platform is anchored by Firely Server (formerly Vonk) — a certified production-grade FHIR server with native support for MongoDB and SQL Server, deployable on Windows, Linux, macOS, Docker, and Kubernetes across on-premise, Azure, AWS, and Google Cloud. Firely Server is G10, ONC, and ISiK certified and supports SMART on FHIR, Bulk Data, CDS Hooks, Subscriptions, Terminology Services, and FHIR Mapping. The product family also includes Simplifier.net (the global FHIR profile registry and package server hosting ~9,000 projects, 40,000+ profiles, and 1,600+ implementation guides), Forge (FHIR
  profile editor), Firely Terminal (command-line FHIR tool with FQL/FSH/FHIRPath support), the open-source Firely .NET SDK (the de-facto reference C# FHIR library), the firely-cql-sdk for Clinical Quality Language, the Firely Validator API, FHIR Facade, Firely Server Ingest, and Firely Auth. Customers include UCSF, Humana, Roche, NHS, Opala, and the World Health Organization. Firely does not operate a hosted multi-tenant FHIR-as-a-service offering with a public REST endpoint; customers run Firely Server in their own environments. The public developer surface is therefore the Firely software products (Firely Server, .NET SDK, Terminal), the Simplifier.net package and registry APIs, and the open HL7 FHIR REST API contract that every Firely Server instance implements.
features:
- Firely Server (Vonk) — certified production FHIR server supporting FHIR R4, R4B, R5, and STU3
- G10, ONC Health IT, and ISiK (German interoperability) certifications
- MongoDB and SQL Server storage backends with flexible schemas
- Deployment on Windows, Linux, macOS, Docker, and Kubernetes via official Helm Charts
- Cloud-portable across Azure, AWS, Google Cloud, on-premise, and hybrid
- Native FHIR validation against profiles, extensions, and value sets
- SMART on FHIR authentication and authorization (latest version)
- Bulk Data Access ($export) for population-scale data exchange
- Terminology Service module ($validate-code, $expand, $lookup, $translate)
- FHIR Mapping Language engine and CDS Hooks support
- Subscriptions and PubSub for event-driven workflows
- Custom search parameters, conformance resources, and request/response interception
- Encryption at rest and in transit; event logging enabled by default
- Firely .NET SDK — official open-source C# FHIR library (de-facto reference SDK)
- Firely CQL SDK — Clinical Quality Language execution engine for .NET
- Firely Terminal — CLI for FHIR validation, FQL, FSH compilation, FHIRPath, package management
- Simplifier.net — global FHIR registry hosting 9,000+ projects and 40,000+ profiles
- Forge — desktop FHIR profile editor integrated with Simplifier
- Firely Validator API — standalone FHIR resource validation service
- FHIR Facade — adapter for exposing non-FHIR backends through a FHIR API
- Firely Server Ingest — high-volume FHIR data ingestion pipeline
- Firely Auth — SMART-on-FHIR-compatible authentication component
- Co-developers of HL7 FHIR (founders Ewout Kramer and Martijn Harthoorn on FHIR core team)
- Customers include UCSF, Humana, Roche, NHS, WHO, and Opala
- FHIR consulting, training (profiling, SDK, quality measures), and implementation services
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firely-server.png
layout: provider
modified: '2026-09-16'
name: Firely
nav: Providers
network: true
overview: 'Firely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Catalog API, Simplifier.net FHIR Package API, and 1 more. Tagged areas include FHIR, HL7, Healthcare, Health IT, and Interoperability.


  The Firely catalog on APIs.io includes 1 Spectral governance ruleset.


  Firely''s developer surface includes developer portal, documentation, tooling, code examples, pricing, signup flow, training material, and 50 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Firely API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: firely-server-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 31.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.17
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 53.0
    developer_ergonomics: 41.2
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/firely-server/firely-server-2026-06-20T181232.png
security:
- kind: domain-security
  name: Firely Domain Security
  slug: firely-server-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: firely-server
tags:
- FHIR
- HL7
- Healthcare
- Health IT
- Interoperability
- Clinical Data
- FHIR Server
- Vonk
- Simplifier
- Forge
- Terminology
- SMART on FHIR
- Bulk Data
- CDS Hooks
- Implementation Guides
- .NET SDK
- CQL
- Profile Registry
website: https://fire.ly
---
