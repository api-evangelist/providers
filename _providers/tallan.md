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
  href: https://artifacts.apis.io/tallan/security/tallan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ey.com/en_us/alliances/microsoft/
created: '2026-07-17'
description: Tallan was a Hartford, Connecticut technology consultancy, founded in 1985, that built custom Microsoft- and Azure-powered solutions — application modernization, e-commerce and web development, user experience, mobile, cloud, data, and AI/ML — for clients in manufacturing, consumer packaged goods, pharma, healthcare, and state and local government. In February 2023 Tallan was acquired by EY US and folded into EY's Microsoft services group; the tallan.com domain now 301-redirects to EY's Microsoft alliance page. Tallan operated as a professional-services consultancy and never published a public API, developer portal, SDKs, or event surface, so there is no API to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tallan.png
layout: provider
modified: '2026-07-21'
name: Tallan
nav: Providers
network: true
overview: Tallan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Microsoft, Microsoft Azure, and Cloud.
random_paper: 36
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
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
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tallan/tallan-2026-09-02T162503.png
security:
- kind: domain-security
  name: Tallan Domain Security
  slug: tallan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tallan
tags:
- Company
- Consulting
- Microsoft
- Microsoft Azure
- Cloud
- Professional Services
- IT Consulting
- Acquired
website: https://www.ey.com/en_us/alliances/microsoft/
---
