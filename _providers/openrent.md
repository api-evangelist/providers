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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenRent provides a rental marketplace platform; public documentation is hosted on their help site but no machine‑readable API contract was found.
  name: OpenRent API
  slug: openrent-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/openrent/vendors/openrent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openrent-vendors.yml
- group: agent
  href: https://artifacts.apis.io/openrent/llms/openrent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openrent-llms.txt
- group: agent
  href: https://artifacts.apis.io/openrent/well-known/openrent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openrent-well-known.yml
- group: other
  href: https://artifacts.apis.io/openrent/hosts/openrent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openrent-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openrent.co.uk/terms
- group: operate
  title: ''
  type: Support
  url: https://help.openrent.co.uk/hc/en-gb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openrent.co.uk/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.openrent.co.uk/press
- group: company
  title: ''
  type: Blog
  url: https://blog.openrent.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://help.openrent.co.uk/
- group: auth
  href: https://artifacts.apis.io/openrent/security/openrent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openrent.co.uk
coverage:
  checked: '2026-12-17'
  detail: Documentation is public but no OpenAPI/AsyncAPI/GraphQL spec could be retrieved from any discovered host.
  evidence:
  - status: 200
    url: https://api.co.uk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OpenRent is a UK‑based online rental marketplace that connects private landlords with tenants, offering property listings, tenant referencing, rent collection, and landlord services such as insurance and gas‑safety compliance. The platform aims to simplify letting by providing free advertising, transparent fees, and tools for managing tenancies end‑to‑end.
image: http://staticcdn.openrent.co.uk/images/logos/meta/share-graphic-2.jpg
layout: provider
modified: '2026-12-17'
name: Openrent
nav: Providers
network: true
overview: 'Openrent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Marketplace, Rentals, and United Kingdom.


  Openrent''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Openrent Domain Security
  slug: openrent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openrent
tags:
- Company
- Real Estate
- Marketplace
- Rentals
- United Kingdom
website: https://www.openrent.co.uk
---
