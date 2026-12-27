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
- description: API reference not publicly documented; no machine‑readable contract found.
  name: Ajman Bank API
  slug: ajman-bank-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ajman-bank/hosts/ajman-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ajman-bank-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ajmanbank.ae/site/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ajmanbank.ae/site/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/ajman-bank/security/ajman-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ajman-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ajmanbank.ae
created: '2026-11-29'
description: Ajman Bank is a leading Islamic financial institution in the United Arab Emirates, headquartered in Ajman. Established in 2009 and listed on the Dubai Financial Market, the bank offers Shari'ah‑compliant banking services to individuals, businesses, and government entities. It focuses on financial inclusion, sustainable development, and delivering value‑based services aligned with the UAE’s Vision 2031. The bank’s network includes branches and ATMs across the country, and it holds a 25% government shareholding.
layout: provider
modified: '2026-11-29'
name: Ajman Bank
nav: Providers
network: true
overview: Ajman Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Islamic Finance, United Arab Emirates, and Financial Services.
random_paper: 16
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ajman-bank/ajman-bank-2026-12-08T191943.png
security:
- kind: domain-security
  name: Ajman Bank Domain Security
  slug: ajman-bank-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ajman-bank
tags:
- Company
- Banking
- Islamic Finance
- United Arab Emirates
- Financial Services
website: https://www.ajmanbank.ae
---
