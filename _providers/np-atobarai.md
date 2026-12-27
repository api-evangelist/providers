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
  href: https://artifacts.apis.io/np-atobarai/hosts/np-atobarai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/np-atobarai-hosts.yml
- group: other
  href: https://artifacts.apis.io/np-atobarai/vendors/np-atobarai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/np-atobarai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.np-atobarai.jp/hc/ja
- group: docs
  title: ''
  type: Documentation
  url: https://help.np-atobarai.jp/
- group: auth
  href: https://artifacts.apis.io/np-atobarai/security/np-atobarai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/np-atobarai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://np-atobarai.jp/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corp.netprotections.com/privacypolicy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://np-atobarai.jp/terms/terms.html
- group: other
  href: https://artifacts.apis.io/np-atobarai/privacy/np-atobarai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/np-atobarai-privacy-policy.yml
coverage:
  checked: '2026-10-26'
  detail: The provider's website presents only HTML pages without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://np-atobarai.jp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: NP Atobarai (Net Protections) provides a post‑pay service in Japan, allowing consumers to purchase items and settle invoices later. The platform offers features such as NP points for exchanges and prizes, invoice re‑issuance, and a FAQ covering payment methods and member benefits. It targets convenience store shoppers and online buyers seeking flexible payment options, positioning itself as a fintech solution for after‑sale transactions.
layout: provider
modified: '2026-10-26'
name: NP Atobarai (Net Protections)
nav: Providers
network: true
overview: 'NP Atobarai (Net Protections) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Japan, Post-pay, and Consumer.


  NP Atobarai (Net Protections)''s developer surface includes support, documentation, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.9
      facet: regulatory
      mean: 19.5
      score: 6.8
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/np-atobarai/np-atobarai-2026-11-03T140324.png
security:
- kind: domain-security
  name: NP Atobarai (Net Protections) Domain Security
  slug: np-atobarai-domain-security
  summary_line: TLSv1.3
slug: np-atobarai
tags:
- Fintech
- Payments
- Japan
- Post-pay
- Consumer
website: https://np-atobarai.jp/
---
