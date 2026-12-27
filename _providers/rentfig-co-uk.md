---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rentfig.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentfig.co.uk/privacy
- group: commercial
  href: https://artifacts.apis.io/rentfig-co-uk/plans/rentfig-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rentfig-co-uk-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/rentfig-co-uk/security/rentfig-co-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rentfig-co-uk-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/rentfig-co-uk/llms/rentfig-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentfig-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/rentfig-co-uk/well-known/rentfig-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rentfig-co-uk-security.txt
- group: auth
  href: https://artifacts.apis.io/rentfig-co-uk/well-known/rentfig-co-uk-rentfig-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rentfig-co-uk-rentfig-security.txt
- group: agent
  href: https://artifacts.apis.io/rentfig-co-uk/well-known/rentfig-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rentfig-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/rentfig-co-uk/hosts/rentfig-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rentfig-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/rentfig-co-uk/vendors/rentfig-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rentfig-co-uk-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.rentfig.co.uk/help
- group: company
  title: ''
  type: Newsroom
  url: https://www.rentfig.co.uk/press
- group: start
  title: ''
  type: Login
  url: https://www.rentfig.co.uk/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rentfig.co.uk/features/tenant-onboarding
- group: auth
  href: https://artifacts.apis.io/rentfig-co-uk/security/rentfig-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rentfig-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rentfig-co-uk/security/rentfig-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentfig-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rentfig.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rentfig.co.uk/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentfig.co.uk/pricing
- group: company
  title: ''
  type: About
  url: https://www.rentfig.co.uk/about
coverage:
  checked: '2026-11-23'
  detail: MCP endpoint https://www.rentfig.co.uk/api/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://www.rentfig.co.uk/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-23'
description: RentFig provides landlord software for self-managing and HMO landlords in the UK. The platform offers features such as rent tracking, invoicing, compliance monitoring, AI‑assisted assistance, tenant onboarding, referencing, making‑tax‑digital integration, and a range of tools for property management. It is registered in England and Wales (company number 17437632) and serves UK landlords with a free tier and paid plans.
image: https://www.rentfig.co.uk/opengraph-image.png
layout: provider
modified: '2026-11-23'
name: RentFig
nav: Providers
network: true
overview: 'RentFig is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Landlord Software, Property Management, United Kingdom, and Real Estate.


  RentFig''s developer surface includes support, getting-started guide, documentation, pricing, and 16 more developer resources.'
plans:
- name: RentFig Plans Pricing
  plan_count: 4
  slug: rentfig-co-uk-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 9.5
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
  previous_composite: 26.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RentFig Domain Security
  slug: rentfig-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RentFig Vulnerability Disclosure
  slug: rentfig-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rentfig-co-uk
tags:
- Company
- Landlord Software
- Property Management
- United Kingdom
- Real Estate
website: https://rentfig.co.uk/
---
