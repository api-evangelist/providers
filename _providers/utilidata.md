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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/utilidata/power-aware-module/issues
- group: company
  title: ''
  type: Website
  url: https://utilidata.com/
- group: other
  title: ''
  type: Product
  url: https://utilidata.com/meet-karman
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utilidata
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/utilidata/power-aware-module
- group: company
  title: ''
  type: Blog
  url: https://utilidata.com/news
- group: operate
  title: ''
  type: Support
  url: https://utilidata.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utilidata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utilidata.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://utilidata.com/careers
- group: other
  href: https://artifacts.apis.io/utilidata/grpc/utilidata-protobuf.yml
  title: ''
  type: Protobuf
  url: grpc/utilidata-protobuf.yml
- group: build
  href: https://artifacts.apis.io/utilidata/packages/utilidata-packages.yml
  title: ''
  type: Packages
  url: packages/utilidata-packages.yml
- group: design
  href: https://artifacts.apis.io/utilidata/conventions/utilidata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/utilidata-conventions.yml
- group: design
  href: https://artifacts.apis.io/utilidata/data-model/utilidata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/utilidata-data-model.yml
- group: design
  href: https://artifacts.apis.io/utilidata/conformance/utilidata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utilidata-conformance.yml
- group: design
  href: https://artifacts.apis.io/utilidata/lifecycle/utilidata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/utilidata-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/utilidata/security/utilidata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utilidata-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/utilidata/llms/utilidata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utilidata-llms.txt
- group: commercial
  href: https://artifacts.apis.io/utilidata/terms/utilidata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/utilidata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/utilidata/privacy/utilidata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/utilidata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/utilidata/eligibility/utilidata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/utilidata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/utilidata/ai-preferences/utilidata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/utilidata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/utilidata/data-license/utilidata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/utilidata-data-license.yml
created: '2026-08-05'
description: 'Utilidata is an Ann Arbor, Michigan software company building Karman, a distributed AI platform that runs on a custom NVIDIA system-on-module embedded directly into electrical infrastructure — smart meters and grid-edge devices on the utility side, PDUs and power trays inside AI data centers. Karman processes high-resolution AC metrology locally (single-cycle waveform statistics at 1+ MS/s sample rates) to produce "data products" such as Power Quality Analytics, enabling millisecond-level power control, GPU/PSU failure prediction, phase balancing and power-aware scheduling. Utilidata publishes the Karman Power Aware Module as Apache-2.0 open source: a Rust reference implementation that serializes Karman data products as Protocol Buffers (package utilidata.karman.bibimbap.v1), transports them over ZeroMQ, and exposes them to Prometheus and TimescaleDB through a Helm-packaged Kubernetes stack. The company has raised a $100M Series C and counts NVIDIA, Microsoft Climate Innovation
  Fund, American Electric Power and Renown Capital Partners among its backers.'
image: https://utilidata.com/static/apple-touch-icon.png
layout: provider
modified: '2026-08-05'
name: Utilidata
nav: Providers
network: true
overview: 'Utilidata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electric Grid, Utilities, and Data Center.


  Utilidata''s developer surface includes engineering blog, support, and 21 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/utilidata/utilidata-2026-09-02T165243.png
security:
- kind: domain-security
  name: Utilidata Domain Security
  slug: utilidata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: utilidata
tags:
- Company
- Energy
- Electric Grid
- Utilities
- Data Center
- Artificial Intelligence
- Edge Computing
- Telemetry
- Protocol Buffers
- Open Source
- Grid Edge
- Power Quality
website: https://utilidata.com/
---
