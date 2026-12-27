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
- group: auth
  href: https://artifacts.apis.io/elevate-services/well-known/elevate-services-investor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elevate-services-investor-security.txt
- group: agent
  href: https://artifacts.apis.io/elevate-services/well-known/elevate-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elevate-services-well-known.yml
- group: other
  href: https://artifacts.apis.io/elevate-services/vendors/elevate-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevate-services-vendors.yml
- group: other
  href: https://artifacts.apis.io/elevate-services/hosts/elevate-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevate-services-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elevate.law/privacy-notices
- group: commercial
  title: ''
  type: Pricing
  url: https://elevate.law/expertise/plans-for-a-different-route-to-qualifying-as-a-solicitor-in-england-wales/
- group: company
  title: ''
  type: Newsroom
  url: https://elevate.law/news/
- group: start
  title: ''
  type: Login
  url: https://elm.elevate.law/services/login
- group: other
  title: ''
  type: Leadership
  url: https://elevate.law/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: company
  title: ''
  type: Website
  url: https://elevate.law/
- group: auth
  href: https://artifacts.apis.io/elevate-services/security/elevate-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevate-services-domain-security.yml
coverage:
  checked: '2026-12-01'
  detail: Elevate Services operates as a private equity marketplace and provides no software API surface.
  evidence:
  - status: 200
    url: https://elevate.law/
  reason: not-a-software-company
  state: none
created: '2026-11-30'
description: Elevate Services is a private company that appears on the Forge Global marketplace, where its stock is listed for trading among private-company investors. The company’s limited public information indicates it operates within the secondary market for private equities, with details about its valuation and financing available through Forge. No dedicated corporate website was found, and the only references are the Forge listing and related marketplace pages.
image: https://elevate.law/wp-content/uploads/2021/08/WEBSITE-BACKEND_LinkedIn.png
layout: provider
modified: '2026-11-30'
name: Elevate Services
nav: Providers
network: true
overview: 'Elevate Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Marketplace, Trading, and Finance.


  Elevate Services'' developer surface includes pricing and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.6
      score: 11.9
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elevate Services Domain Security
  slug: elevate-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elevate-services
tags:
- Company
- Private Equity
- Marketplace
- Trading
- Finance
website: https://elevate.law/
---
