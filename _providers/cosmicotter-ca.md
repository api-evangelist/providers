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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cosmicotter-ca/mcp/cosmicotter-ca-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/cosmicotter-ca-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cosmicotter-ca/llms/cosmicotter-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cosmicotter-ca-llms.txt
- group: other
  href: https://artifacts.apis.io/cosmicotter-ca/hosts/cosmicotter-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cosmicotter-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/cosmicotter-ca/vendors/cosmicotter-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cosmicotter-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cosmicotter-ca/security/cosmicotter-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosmicotter-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cosmicotter.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cosmicotter.ca/offerings
- group: operate
  title: ''
  type: Support
  url: https://www.cosmicotter.ca/contact-me
coverage:
  checked: '2026-10-30'
  detail: Cosmic Otter offers personal ceremony services and does not provide a software API.
  evidence:
  - status: 200
    url: https://www.cosmicotter.ca/
  reason: not-a-software-company
  state: none
created: '2026-10-29'
description: Cosmic Otter offers private 1:1 5-MeO-DMT ceremonies and low-dose sound bath sessions in Victoria, British Columbia, Canada. Led by facilitator Brendon, the service provides synthetic-only ceremonies with careful screening, free consultation, and integration support. The website also shares educational resources about 5-MeO-DMT, safety, legal status, and travel information.
image: https://www.cosmicotter.ca/images/img-4642.jpg
layout: provider
modified: '2026-10-29'
name: cosmicotter-ca
nav: Providers
network: true
overview: 'cosmicotter-ca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 5-MeO-DMT, Ceremonies, Sound Bath, Victoria, and Canada.


  cosmicotter-ca''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cosmicotter-ca/cosmicotter-ca-2026-11-03T125421.png
security:
- kind: domain-security
  name: cosmicotter-ca Domain Security
  slug: cosmicotter-ca-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cosmicotter-ca
tags:
- 5-MeO-DMT
- Ceremonies
- Sound Bath
- Victoria
- Canada
website: https://cosmicotter.ca/
---
