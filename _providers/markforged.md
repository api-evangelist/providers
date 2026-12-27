---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Markforged Agentic Access
  operation_count: 30
  slug: markforged-agentic-access
  summary_line: 30 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Secure, licensed distribution of manufacturer-certified parts for distributed (point-of-need) manufacturing. Built on the Markforged platform (ISO 27001 certified); no separate public developer API is
  name: Markforged Digital Source
  slug: digital-source
- baseURL: https://www.eiger.io/api/v3
  baseurl_source: declared
  description: The Builds API from Markforged — 5 operation(s) for builds.
  name: Markforged Builds API
  slug: markforged-builds-api
- baseURL: https://www.eiger.io/api/v3
  baseurl_source: declared
  description: The Devices API from Markforged — 4 operation(s) for devices.
  name: Markforged Devices API
  slug: markforged-devices-api
- baseURL: https://www.eiger.io/api/v3
  baseurl_source: declared
  description: The Organizations API from Markforged — 3 operation(s) for organizations.
  name: Markforged Organizations API
  slug: markforged-organizations-api
- baseURL: https://www.eiger.io/api/v3
  baseurl_source: declared
  description: The Parts API from Markforged — 6 operation(s) for parts.
  name: Markforged Parts API
  slug: markforged-parts-api
- baseURL: https://www.eiger.io/api/v3
  baseurl_source: declared
  description: The Print Jobs API from Markforged — 3 operation(s) for print jobs.
  name: Markforged Print Jobs API
  slug: markforged-print-jobs-api
- baseURL: https://www.eiger.io/api/v3
  baseurl_source: declared
  description: The Printed Parts API from Markforged — 3 operation(s) for printed parts.
  name: Markforged Printed Parts API
  slug: markforged-printed-parts-api
artifact_total: 21
collections:
- collection_type: open
  name: Eiger API V3 Builds API
  slug: open-markforged-builds-api
- collection_type: open
  name: Eiger API V3 Builds Devices API
  slug: open-markforged-devices-api
- collection_type: open
  name: Eiger API V3 Builds Organizations API
  slug: open-markforged-organizations-api
- collection_type: open
  name: Eiger API V3 Builds Parts API
  slug: open-markforged-parts-api
- collection_type: open
  name: Eiger API V3 Builds Print Jobs API
  slug: open-markforged-print-jobs-api
- collection_type: open
  name: Eiger API V3 Builds Printed Parts API
  slug: open-markforged-printed-parts-api
- collection_type: open
  name: Eiger API V3
  slug: open-markforged
common:
- group: other
  href: https://artifacts.apis.io/markforged/capabilities/markforged-capability-edges.yml
  title: Markforged Business Capability Map
  type: CapabilityMap
  url: capabilities/markforged-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/markforged/agentic-access/markforged-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/markforged-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/markforged/security/markforged-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markforged-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/markforged/authentication/markforged-authentication.yml
  title: ''
  type: Authentication
  url: authentication/markforged-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarkForged
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/markforged
- group: company
  title: ''
  type: Website
  url: https://markforged.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.eiger.io/developer
- group: commercial
  href: https://artifacts.apis.io/markforged/plans/markforged-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markforged-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/markforged/rate-limits/markforged-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/markforged-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/markforged/finops/markforged-finops.yml
  title: ''
  type: FinOps
  url: finops/markforged-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://markforged.com/resources/blog
created: '2026-06-20'
description: Markforged builds industrial additive manufacturing systems - composite (FX, Onyx, X-series) and metal (Metal X, PX100) 3D printers - managed through the Eiger cloud software platform. The Eiger API (V3) exposes a REST interface over HTTP Basic Auth for managing devices, builds, print jobs, and parts, letting customers integrate Markforged additive workflows into ERP, MES, PLM, and other factory systems. Digital Source extends the platform with secure, licensed distribution of manufacturer-certified parts for distributed manufacturing.
finops:
- has_sources: true
  method: generated
  name: Markforged Finops
  primary_unit: ''
  service_category: Manufacturing and Additive Manufacturing
  slug: markforged-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/markforged.png
layout: provider
modified: '2026-06-20'
name: Markforged
nav: Providers
network: true
overview: 'Markforged publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Builds API, Devices API, Organizations API, and 4 more. Tagged areas include 3D Printing, Industrial, Eiger, and Fleet Management.


  The Markforged catalog on APIs.io includes 1 Spectral governance ruleset.


  Markforged''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Markforged Plans Pricing
  plan_count: 4
  slug: markforged-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Markforged Rate Limits
  slug: markforged-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Markforged API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: markforged-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 31.4
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/markforged/markforged-2026-06-20T184959.png
security:
- kind: authentication
  name: Markforged Authentication
  slug: markforged-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Markforged Domain Security
  slug: markforged-domain-security
  summary_line: TLSv1.3 · DMARC
slug: markforged
tags:
- 3D Printing
- Industrial
- Eiger
- Fleet Management
website: https://markforged.com
---
