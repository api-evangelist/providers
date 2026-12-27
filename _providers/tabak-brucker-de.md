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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tabak-brucker-de/llms/tabak-brucker-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tabak-brucker-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/tabak-brucker-de/well-known/tabak-brucker-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tabak-brucker-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/tabak-brucker-de/hosts/tabak-brucker-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tabak-brucker-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tabak-brucker-de/security/tabak-brucker-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabak-brucker-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tabak-brucker.de/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tabak-brucker.de/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tabak-brucker.de/agb
- group: other
  title: ''
  type: Imprint
  url: https://www.tabak-brucker.de/impressum
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.tabak-brucker.de/mcp
  - status: 200
    url: https://tabak-brucker.de/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Tabak Brucker is a family‑owned German retailer of tobacco products, cigarettes, e‑cigarettes, liquids, shisha and accessories, operating since 1920 in Rosenheim. The online shop offers a wide selection of brands, fast delivery within Germany, and emphasizes customer service, trusted‑shop certification, and compliance with age‑verification regulations. It presents detailed information about its history, product range, payment and shipping terms, and privacy policy on its website.
image: https://www.tabak-brucker.de/images/shop_logo_sm.png
layout: provider
modified: '2026-11-26'
name: Tabak Brucker
nav: Providers
network: true
overview: Tabak Brucker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tobacco, IQOS, and Shisha.
random_paper: 36
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tabak Brucker Domain Security
  slug: tabak-brucker-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tabak-brucker-de
tags:
- Tobacco
- IQOS
- Shisha
website: https://www.tabak-brucker.de/
---
