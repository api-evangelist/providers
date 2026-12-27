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
- group: auth
  href: https://artifacts.apis.io/miim/security/miim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.miim.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/miim-inc
created: '2026-07-17'
description: mi|im (pronounced "mime", for Movement Imaging | Intelligence Matters) develops proprietary machine-learning and computer-vision technology that turns movement into intelligence for retail. Its movement-imaging platform analyzes and optimizes how people flow through physical space, helping retailers improve customer experience, drive operational efficiency, and detect and respond to events. Surfaced as a portfolio company of balderton-capital; no public API, developer portal, or documentation was found during enrichment (the miim.ai domain currently returns a parked WordPress error page).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/miim.png
layout: provider
modified: '2026-07-20'
name: miim
nav: Providers
network: true
overview: miim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Computer Vision, Movement Intelligence, and Analytics.
random_paper: 28
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/miim/miim-2026-08-07T172912.png
security:
- kind: domain-security
  name: miim Domain Security
  slug: miim-domain-security
  summary_line: DMARC
slug: miim
tags:
- Company
- Retail
- Computer Vision
- Movement Intelligence
- Analytics
- Artificial Intelligence
website: https://www.miim.ai/
---
