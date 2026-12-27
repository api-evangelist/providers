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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Doroni provides an advanced air mobility platform; API details are not publicly documented.
  name: Doroni API
  slug: doroni-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/doroni/hosts/doroni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doroni-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doroni.io/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doroni.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://doroni.io/news
- group: auth
  href: https://artifacts.apis.io/doroni/security/doroni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doroni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doroni.io/
- group: commercial
  href: https://artifacts.apis.io/doroni/terms/doroni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doroni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doroni/privacy/doroni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doroni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doroni/eligibility/doroni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doroni-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/doroni/data-license/doroni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doroni-data-license.yml
coverage:
  checked: '2026-10-24'
  detail: The provider's documentation pages are JavaScript-rendered and no OpenAPI or other machine-readable contract could be retrieved.
  evidence:
  - status: 200
    url: https://doroni.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-24'
description: Doroni is an advanced air mobility company developing eVTOL flying cars, notably the H1‑X model. It offers personal aerial transportation, has secured over 20,500 investors, raised $55M+, and provides pre‑order options via its website. The company aims to reshape personal mobility by combining flight freedom with practical travel, targeting a future where individuals can own and operate their own flying vehicles.
image: https://framerusercontent.com/assets/wP7AIdPlDqg9be9lwOWzPzI58.png
layout: provider
modified: '2026-10-24'
name: Doroni
nav: Providers
network: true
overview: Doroni is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Air Mobility, eVTOL, Flying Cars, and Aerospace.
random_paper: 11
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doroni/doroni-2026-11-03T130950.png
security:
- kind: domain-security
  name: Doroni Domain Security
  slug: doroni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: doroni
tags:
- Company
- Air Mobility
- eVTOL
- Flying Cars
- Aerospace
website: https://doroni.io/
---
