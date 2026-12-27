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
- group: other
  href: https://artifacts.apis.io/aareal-bank/hosts/aareal-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aareal-bank-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aareal-bank.com/datenschutz
- group: company
  title: ''
  type: Newsroom
  url: https://www.aareal-bank.com/verantwortung/fortschritte-berichten/news/archiv/2026
- group: auth
  href: https://artifacts.apis.io/aareal-bank/security/aareal-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aareal-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aareal-bank.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://aareal-bank.com
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Aareal Bank AG is a leading international real estate financing specialist headquartered in Germany. It provides corporate banking, mortgage financing, and investment solutions across Europe and worldwide, serving institutional investors, property developers, and private clients. The bank focuses on sustainable financing, digital transformation, and offers a broad portfolio of services including corporate banking, electronic payments, mortgage products, and asset management. Its website presents detailed corporate governance, financial reports, and a range of digital banking solutions.
image: https://www.aareal-bank.com/aareal-bank.png
layout: provider
modified: '2026-12-06'
name: Aareal Bank
nav: Providers
network: true
overview: Aareal Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Real Estate, Finance, Corporate Banking, and Germany.
random_paper: 31
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aareal-bank/aareal-bank-2026-12-08T090759.png
security:
- kind: domain-security
  name: Aareal Bank Domain Security
  slug: aareal-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aareal-bank
tags:
- Banking
- Real Estate
- Finance
- Corporate Banking
- Germany
website: https://www.aareal-bank.com
---
