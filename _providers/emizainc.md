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
- group: agent
  href: https://artifacts.apis.io/emizainc/llms/emizainc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emizainc-llms.txt
- group: other
  href: https://artifacts.apis.io/emizainc/hosts/emizainc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emizainc-hosts.yml
- group: other
  href: https://artifacts.apis.io/emizainc/vendors/emizainc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emizainc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emizainc.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emizainc.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.emizainc.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.emizainc.com/blog/
- group: auth
  href: https://artifacts.apis.io/emizainc/security/emizainc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emizainc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emizainc.com
coverage:
  checked: '2026-12-01'
  detail: Emiza's website provides HTML documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 0
    url: https://api.emizainc.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Emiza is a 3PL logistics and supply chain services company based in India, offering warehousing, fulfillment, last‑mile delivery, ocean freight, road & rail transport, customs brokerage, and international shipping solutions for growing brands. The company provides a network of nationwide warehouses and a digital platform to manage inventory, orders, and deliveries across multiple channels.
image: https://www.emizainc.com/wp-content/uploads/elementor/thumbs/Banner-small-copy_01-rs4jcnagv8wqierylw00imgmzlj86fz3bok198qvwg.jpg
layout: provider
modified: '2026-12-01'
name: Emiza
nav: Providers
network: true
overview: 'Emiza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3PL, Logistics, Warehousing, Fulfilment, and Last Mile Delivery.


  Emiza''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emiza Domain Security
  slug: emizainc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emizainc
tags:
- 3PL
- Logistics
- Warehousing
- Fulfilment
- Last Mile Delivery
- Supply Chain
- Omnichannel
- Technology
website: https://www.emizainc.com
---
