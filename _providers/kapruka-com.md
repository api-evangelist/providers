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
    agentic_commerce: self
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/kapruka-com/well-known/kapruka-com-kapruka-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kapruka-com-kapruka-security.txt
- group: auth
  href: https://artifacts.apis.io/kapruka-com/security/kapruka-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kapruka-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/kapruka-com/llms/kapruka-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kapruka-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kapruka-com/well-known/kapruka-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kapruka-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/kapruka-com/well-known/kapruka-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kapruka-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kapruka-com/well-known/kapruka-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kapruka-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kapruka-com/hosts/kapruka-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kapruka-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kapruka-com/vendors/kapruka-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kapruka-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kapruka.com/contactUs/privacyPolicy.jsp
- group: company
  title: ''
  type: Blog
  url: https://blog.kapruka.com/
- group: auth
  href: https://artifacts.apis.io/kapruka-com/security/kapruka-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kapruka-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kapruka-com/security/kapruka-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kapruka-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kapruka.com/
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine‑readable contract was found after probing known hosts.
  evidence:
  - status: 0
    url: https://api.kapruka.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: KapRuka is Sri Lanka’s first and largest locally owned e‑commerce enterprise, founded in 2003. It operates an online marketplace serving Sri Lankan and expatriate consumers, offering a wide range of products from gifts to groceries. The company is incorporated as Kapruka Dot Com (Private) Limited and has grown into a public limited company, with a corporate office in Nugegoda and a presence across multiple digital channels.
layout: provider
modified: '2026-11-13'
name: Kapruka
nav: Providers
network: true
overview: 'Kapruka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Sri Lanka, Online Marketplace, Gifts, and Retail.


  Kapruka''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 9.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sri-lanka
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kapruka Domain Security
  slug: kapruka-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kapruka Vulnerability Disclosure
  slug: kapruka-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kapruka-com
tags:
- E-Commerce
- Sri Lanka
- Online Marketplace
- Gifts
- Retail
website: https://kapruka.com/
---
