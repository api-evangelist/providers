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
  href: https://artifacts.apis.io/bridgit-com/llms/bridgit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bridgit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bridgit-com/hosts/bridgit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bridgit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bridgit-com/vendors/bridgit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bridgit-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bridgit.com.au/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bridgit.com.au/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.bridgit.com.au/login
- group: company
  title: ''
  type: Blog
  url: https://www.bridgit.com.au/blog
- group: auth
  href: https://artifacts.apis.io/bridgit-com/security/bridgit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bridgit.com.au
coverage:
  checked: '2026-12-13'
  detail: Bridgit provides a finance platform with no public API documentation or machine‑readable contracts discovered.
  evidence:
  - status: 200
    url: https://www.bridgit.com.au
  reason: tenant-only
  state: none
created: '2026-12-12'
description: Bridgit provides bridging finance solutions, allowing homebuyers to purchase a new property before selling their existing one. Their platform offers quick approvals, typically within 24 hours, and features no monthly repayments during the bridging period. Customers can apply online, accessing flexible loan amounts tailored to their needs, with transparent terms and a focus on simplifying the transition between homes.
image: https://cdn.prod.website-files.com/68e9c814fa7d31b049f8e6e7/69843cdc320ef1b5974625d6_BR079_Open%20Graph%20Image_V1.jpg
layout: provider
modified: '2026-12-12'
name: Bridgit
nav: Providers
network: true
overview: 'Bridgit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Real Estate, Bridging Loans, Home Buyers, and Australia.


  Bridgit''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bridgit Domain Security
  slug: bridgit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bridgit-com
tags:
- Finance
- Real Estate
- Bridging Loans
- Home Buyers
- Australia
website: https://www.bridgit.com.au
---
