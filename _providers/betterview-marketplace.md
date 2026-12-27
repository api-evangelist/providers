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
  - '{''url'': ''https://betterview.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.nearmap.com/products/betterview — a different registrable domain (betterview.com -> nearmap.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Order and retrieve property profiles (RSI, peril risks, flags, Partner Connect), manage PropertyPulse monitoring, and query PropertyNow datasets by address or coordinates. Bearer-token authenticated; '
  name: Betterview Property Intelligence API
  slug: betterview-property-intelligence-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nearmap.com/blog
- group: company
  title: ''
  type: Website
  url: https://betterview.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.betterview.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.betterview.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev.betterview.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.betterview.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://dev.betterview.com/discuss
- group: auth
  href: https://artifacts.apis.io/betterview-marketplace/authentication/betterview-marketplace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betterview-marketplace-authentication.yml
- group: design
  href: https://artifacts.apis.io/betterview-marketplace/conventions/betterview-marketplace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/betterview-marketplace-conventions.yml
- group: agent
  href: https://artifacts.apis.io/betterview-marketplace/llms/betterview-marketplace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betterview-marketplace-llms.txt
- group: agent
  href: https://artifacts.apis.io/betterview-marketplace/mcp/betterview-marketplace-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/betterview-marketplace-mcp.yml
- group: agent
  href: https://artifacts.apis.io/betterview-marketplace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/betterview-marketplace/security/betterview-marketplace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterview-marketplace-domain-security.yml
created: '2026-07-17'
description: Betterview is a market-leading Property Intelligence platform that delivers actionable insights to property & casualty insurance underwriters, agents, and insureds to increase efficiency and profitability. Its API lets carriers order and retrieve property profiles enriched with the Roof Spotlight Index (RSI), peril risks, flags, and third-party Partner Connect data, subscribe properties to PropertyPulse monitoring, and query PropertyNow pre-processed datasets by address or coordinates. Betterview integrates with core insurance systems including Guidewire (a Marketplace accelerator for PolicyCenter 10), Duck Creek, and Socotra, and supports SSO, Secure FTP, ImageRight drop, an embeddable geospatial iframe UI, and an External Data Warehouse (EDW) SQL connection.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betterview-marketplace.png
layout: provider
modified: '2026-10-06'
name: BetterView Marketplace
nav: Providers
network: true
overview: 'BetterView Marketplace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Intelligence, Insurance, Insurtech, and Geospatial.


  BetterView Marketplace''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, and 7 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 16.6
      score: 8.0
      weight: 0.15
    base: 18.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betterview-marketplace/betterview-marketplace-2026-07-25T202815.png
security:
- kind: authentication
  name: BetterView Marketplace Authentication
  slug: betterview-marketplace-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BetterView Marketplace Domain Security
  slug: betterview-marketplace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Order and retrieve a Betterview property profile
  slug: betterview-marketplace-order-property-profile
  url: https://artifacts.apis.io/betterview-marketplace/skills/betterview-marketplace-order-property-profile.md
slug: betterview-marketplace
tags:
- Company
- Property Intelligence
- Insurance
- Insurtech
- Geospatial
- Underwriting
- Property Data
- Risk Management
website: https://betterview.com
---
