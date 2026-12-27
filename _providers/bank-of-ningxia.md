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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bank-of-ningxia/hosts/bank-of-ningxia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bank-of-ningxia-hosts.yml
- group: other
  href: https://artifacts.apis.io/bank-of-ningxia/vendors/bank-of-ningxia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bank-of-ningxia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-ningxia/security/bank-of-ningxia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-ningxia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-09-27'
  detail: The bank's website is a JavaScript-heavy portal with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.bankofnx.com.cn
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Bank of Ningxia is a regional commercial bank headquartered in Yinchuan, Ningxia, China. Established in 1998, it provides personal and corporate banking services including deposits, loans, online and mobile banking, and payment services across the Ningxia region. The bank is listed among China’s top 100 banks and continues to expand its digital channels.
layout: provider
modified: '2026-09-27'
name: Bank of Ningxia
nav: Providers
network: true
overview: Bank of Ningxia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bank, Finance, China, Commercial Banking, and Ningxia.
random_paper: 25
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.81
  coverage:
    artifact_dirs: 5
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bank-of-ningxia/bank-of-ningxia-2026-10-11T101532.png
security:
- kind: domain-security
  name: Bank of Ningxia Domain Security
  slug: bank-of-ningxia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bank-of-ningxia
tags:
- Bank
- Finance
- China
- Commercial Banking
- Ningxia
website: https://www.nasdaqprivatemarket.com/
---
