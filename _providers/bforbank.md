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
  href: https://artifacts.apis.io/bforbank/hosts/bforbank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bforbank-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://customers.bforbank.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.bforbank.com/blog
- group: auth
  href: https://artifacts.apis.io/bforbank/security/bforbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bforbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bforbank.com
coverage:
  checked: '2026-09-28'
  detail: The OpenAPI endpoint returns an HTML page rendered by Next.js instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.bforbank.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: Bforbank is a French digital bank offering online banking services, credit cards, savings accounts, loans, and investment products. It emphasizes a human‑centric digital experience, providing secure banking, personalized offers, and a range of financial tools through its web and mobile platforms. The bank aims to combine simplicity with comprehensive financial services for individuals and businesses.
layout: provider
modified: '2026-09-28'
name: Bforbank
nav: Providers
network: true
overview: 'Bforbank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Digital Bank, France, and Fintech.


  Bforbank''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 7.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bforbank/bforbank-2026-10-11T102048.png
security:
- kind: domain-security
  name: Bforbank Domain Security
  slug: bforbank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bforbank
tags:
- Company
- Banking
- Digital Bank
- France
- Fintech
website: https://www.bforbank.com
---
