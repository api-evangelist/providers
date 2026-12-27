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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/fulfiller-com/conformance/fulfiller-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fulfiller-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fulfiller-com/llms/fulfiller-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fulfiller-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fulfiller-com/well-known/fulfiller-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fulfiller-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fulfiller-com/hosts/fulfiller-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fulfiller-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fulfiller-com/vendors/fulfiller-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fulfiller-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.fulfiller.com/iastudio/login/
- group: auth
  href: https://artifacts.apis.io/fulfiller-com/security/fulfiller-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fulfiller-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fulfiller.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://fulfiller.com/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: Fulfiller is an online printing service offering affordable, fast, and high‑quality printed communication materials such as flyers, business cards, banners, roll‑ups, and promotional items. They guarantee free and rapid delivery, focusing on customer satisfaction and a wide range of formats for small to large orders, serving businesses and individuals across France.
image: https://www.fulfiller.com/media/logo/stores/2/fulfiller_og_image.png
layout: provider
modified: '2026-11-08'
name: Fulfiller
nav: Providers
network: true
overview: Fulfiller publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Printing, E-Commerce, Marketing, France, and Small Business.
random_paper: 9
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 9.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fulfiller-com/fulfiller-com-2026-12-08T211005.png
security:
- kind: domain-security
  name: Fulfiller Domain Security
  slug: fulfiller-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fulfiller-com
tags:
- Printing
- E-Commerce
- Marketing
- France
- Small Business
website: https://fulfiller.com/
---
