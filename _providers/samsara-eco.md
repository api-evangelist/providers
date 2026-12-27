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
  href: https://artifacts.apis.io/samsara-eco/security/samsara-eco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samsara-eco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.samsaraeco.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.samsaraeco.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/samsara-eco/privacy/samsara-eco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/samsara-eco-privacy-policy.yml
created: '2026-07-17'
description: Samsara Eco is an Australian climate-technology company pioneering enzymatic recycling, a process that uses engineered enzymes to break plastics and synthetic textiles down into their molecular building blocks so they can be infinitely remade into new materials with no loss of quality. Spun out of the Australian National University, the company recovers nylon and polyester from mixed and coloured textile and plastic waste and partners with global brands to build a circular materials supply chain. It is a materials-science and biotech company rather than an API provider, and has no public developer, API, or technical integration surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/samsara-eco.png
layout: provider
modified: '2026-07-21'
name: Samsara Eco
nav: Providers
network: true
overview: Samsara Eco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recycling, Circular Economy, Biotechnology, and Sustainability.
random_paper: 20
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/samsara-eco/samsara-eco-2026-09-02T154350.png
security:
- kind: domain-security
  name: Samsara Eco Domain Security
  slug: samsara-eco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: samsara-eco
tags:
- Company
- Recycling
- Circular Economy
- Biotechnology
- Sustainability
- Materials Science
- Climate Tech
- Plastics
website: https://www.samsaraeco.com/
---
