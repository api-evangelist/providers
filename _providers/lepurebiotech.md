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
api_count: 1
apis:
- description: LePure Biotech does not appear to publish a public developer API. The website provides product information only.
  name: LePure Biotech API
  slug: lepure-biotech-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lepurebiotech.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lepurebiotech.com/news/
- group: other
  href: https://artifacts.apis.io/lepurebiotech/hosts/lepurebiotech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lepurebiotech-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lepurebiotech/security/lepurebiotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lepurebiotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lepurebiotech.com
created: '2026-12-05'
description: LePure Biotech provides integrated bioprocessing solutions for the biopharmaceutical industry, offering cell culture media, single‑use bioreactors, filtration and purification devices, and cleanroom contamination control products. It serves customers from early‑stage research through commercial manufacturing of protein biologics, vaccines, cell and gene therapies, and traditional pharmaceuticals.
image: https://www.lepurebiotech.com/wp-content/uploads/2024/01/cropped-lepure-logo.png
layout: provider
modified: '2026-12-05'
name: Lepurebiotech
nav: Providers
network: true
overview: Lepurebiotech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bioprocessing, Cell Culture, Single‑Use Technologies, Filtration, and Cleanroom Contamination Control.
random_paper: 27
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lepurebiotech/lepurebiotech-2026-12-08T224423.png
security:
- kind: domain-security
  name: Lepurebiotech Domain Security
  slug: lepurebiotech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lepurebiotech
tags:
- Bioprocessing
- Cell Culture
- Single‑Use Technologies
- Filtration
- Cleanroom Contamination Control
- Biopharmaceutical Manufacturing
website: https://www.lepurebiotech.com
---
