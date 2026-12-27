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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kalray/well-known/kalray-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kalray-well-known.yml
- group: other
  href: https://artifacts.apis.io/kalray/hosts/kalray-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kalray-hosts.yml
- group: other
  href: https://artifacts.apis.io/kalray/vendors/kalray-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kalray-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kalrayinc.com/newsroom
- group: auth
  href: https://artifacts.apis.io/kalray/security/kalray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalray-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kalrayinc.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kalray
- group: company
  title: ''
  type: Blog
  url: https://www.kalrayinc.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kalrayinc.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kalrayinc.com/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://lounge.kalrayinc.com/hc/en-us
coverage:
  checked: '2026-11-24'
  detail: Kalray ships no public web API; its ACE and KaNN SDK documentation sits on the Kalray Lounge support portal, which answers 403 to anonymous requests, and the public GitHub org holds only toolchain ports and a model zoo.
  evidence:
  - status: 403
    url: https://lounge.kalrayinc.com/hc/en-us
  - status: 200
    url: https://github.com/kalray
  reason: customer-only-docs
  state: gated
created: '2026-11-24'
description: Kalray is a French semiconductor company (Montbonnot, France) that designs MPPA manycore processors (Coolidge) for AI and data-intensive acceleration. Its software stack - the AccessCore Embedded (ACE) SDK and the KaNN neural-network SDK - is distributed to customers, with documentation on the customer-only Kalray Lounge support portal; public work lives on GitHub (LLVM, GCC, Linux and QEMU ports, KaNN Model Zoo) and on Hugging Face. No public web API or machine-readable contract was found.
image: https://www.kalrayinc.com/wp-content/uploads/2026/04/Property-1Exponential-data-growth.svg
layout: provider
modified: '2026-11-24'
name: Kalray
nav: Providers
network: true
overview: 'Kalray is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Processors, Artificial Intelligence, and Edge Computing.


  Kalray''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 8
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
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kalray/kalray-2026-12-08T222352.png
security:
- kind: domain-security
  name: Kalray Domain Security
  slug: kalray-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kalray
tags:
- Company
- Semiconductors
- Processors
- Artificial Intelligence
- Edge Computing
- Hardware Acceleration
website: https://kalrayinc.com/
---
