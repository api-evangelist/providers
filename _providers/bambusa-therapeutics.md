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
  href: https://artifacts.apis.io/bambusa-therapeutics/security/bambusa-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bambusa-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bambusatx.com/
- group: company
  title: ''
  type: About
  url: https://bambusatx.com/about/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/bambusa-therapeutics_stock/
coverage:
  checked: '2026-08-06'
  detail: Bambusa is a 2024-founded clinical-stage antibody developer whose only web property, bambusatx.com, is a marketing site sitting entirely behind a SiteGround captcha (every path, including /, answers 202 with an sgcaptcha redirect), while DNS resolves no api./docs./developers./portal. host and no company GitHub organization exists — the product is a bispecific-antibody pipeline, not software, so there is no API to publish.
  evidence:
  - status: 202
    url: https://bambusatx.com/openapi.json
  - status: 202
    url: https://bambusatx.com/.well-known/agent-card.json
  - status: 202
    url: https://bambusatx.com/.well-known/security.txt
  - status: 202
    url: https://bambusatx.com/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: Bambusa Therapeutics, Inc. is a clinical-stage biotechnology company headquartered in the Boston Seaport, founded in 2024 by Shanshan Xu and Helmut Jeggle to develop next-generation bispecific antibodies for immunological and inflammatory (I&I) diseases. Its antibody-engineering platform combines half-life extension with high-concentration subcutaneous delivery, and its pipeline spans dermatology, respiratory, gastroenterology and rheumatology — led by BBT-001 (IL-31 x IL-4Ralpha, in a Phase 1b/2a atopic dermatitis trial) and BBT-002 for COPD. The company raised a Series Seed in 2024, an approximately $90M Series A led by RA Capital Management in February 2025, and an oversubscribed Series A-2 in November 2025. It is a therapeutics developer, not a software vendor, and publishes no public API, SDK or developer program.
layout: provider
modified: '2026-08-06'
name: Bambusa Therapeutics
nav: Providers
network: true
overview: Bambusa Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Immunology.
random_paper: 33
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.92
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bambusa-therapeutics/bambusa-therapeutics-2026-08-07T162119.png
security:
- kind: domain-security
  name: Bambusa Therapeutics Domain Security
  slug: bambusa-therapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bambusa-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Immunology
- Clinical Trials
- Drug Development
- Antibodies
website: https://bambusatx.com/
---
