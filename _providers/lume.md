---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API for automating data mappings and transformations with AI. Create and run Flows, manage target schemas, poll job/run status, and retrieve mapping results. Authenticated with a per-account API '
  name: Lume API
  slug: lume-api
artifact_total: 4
asyncapis:
- description: ''
  name: Lume Webhooks
  slug: lume-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.lume.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lume.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lume.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lume.ai/pages/documentation/getting_started/quickstart.md
- group: agent
  href: https://artifacts.apis.io/lume/llms/lume-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lume-llms.txt
- group: build
  href: https://artifacts.apis.io/lume/packages/lume-packages.yml
  title: ''
  type: Packages
  url: packages/lume-packages.yml
- group: build
  href: https://artifacts.apis.io/lume/packages/lume-packages.yml
  title: ''
  type: SDKs
  url: packages/lume-packages.yml
- group: auth
  href: https://artifacts.apis.io/lume/authentication/lume-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lume-authentication.yml
- group: design
  href: https://artifacts.apis.io/lume/conventions/lume-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lume-conventions.yml
- group: design
  href: https://artifacts.apis.io/lume/asyncapi/lume-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lume-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lume/conformance/lume-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lume-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.lume.ai/pages/documentation/security/security.md
- group: auth
  href: https://artifacts.apis.io/lume/security/lume-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lume-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lume/mcp/lume-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/lume-mcp.yml
- group: design
  href: https://artifacts.apis.io/lume/data-model/lume-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lume-data-model.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lume-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.lume.ai
- group: start
  title: ''
  type: Login
  url: https://app.lume.ai
- group: operate
  title: ''
  type: Support
  url: https://docs.lume.ai/pages/knowledge_base/faq.md
created: '2026-07-17'
description: Lume is an AI-powered customer data integration platform for software teams. Its models handle schema discovery, suggest intelligent field-level data mappings, validate data quality, and generate transformation code automatically, turning a manual data-onboarding process into a fast, repeatable pipeline. Teams create Flows and Projects that map arbitrary source data (CSV/S3, relational databases such as PostgreSQL or Snowflake, and API payloads) to their own internal target schemas. Lume exposes a REST API and first-party Python and TypeScript SDKs, delivers run results via webhooks, and is SOC 2 Type 1 and Type 2 compliant. Backed by General Catalyst, Khosla Ventures, Floodgate, Soma Capital, and Y Combinator; in March 2026 Lume joined Harvey AI.
image: https://app.lume.ai/assets/logo-256.png
layout: provider
modified: '2026-07-20'
name: Lume
nav: Providers
network: true
overview: 'Lume is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Integration, Data Mapping, ETL, and Data Transformation.


  The Lume catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Lume''s developer surface includes documentation, getting-started guide, authentication, signup flow, support, and 14 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 34.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 35.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lume/lume-2026-07-25T225704.png
security:
- kind: authentication
  name: Lume Authentication
  slug: lume-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lume Domain Security
  slug: lume-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lume
tags:
- Company
- Data Integration
- Data Mapping
- ETL
- Data Transformation
- Artificial Intelligence
- Schema-Mapping
- Data Quality
- Developer Tools
website: https://www.lume.ai/
---
