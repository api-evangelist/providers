---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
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
    rate_limit_signal: documented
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
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/farmdrop/conventions/farmdrop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/farmdrop-conventions.yml
- group: auth
  href: https://artifacts.apis.io/farmdrop/authentication/farmdrop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farmdrop-authentication.yml
- group: agent
  href: https://artifacts.apis.io/farmdrop/llms/farmdrop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farmdrop-llms.txt
- group: agent
  href: https://artifacts.apis.io/farmdrop/well-known/farmdrop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farmdrop-well-known.yml
- group: other
  href: https://artifacts.apis.io/farmdrop/hosts/farmdrop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmdrop-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmdrop/vendors/farmdrop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmdrop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planetorganic.com/pages/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.planetorganic.com/pages/signup10
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planetorganic.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.planetorganic.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://www.planetorganic.com/blogs/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FarmDrop
- group: auth
  href: https://artifacts.apis.io/farmdrop/security/farmdrop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmdrop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.farmdrop.com/
created: '2026-12-16'
description: 'FarmDrop is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by atomico) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.shopify.com/s/files/1/0447/7471/9645/files/Black_Logo_Stacked_300x_3f33e68b-7107-463a-9bac-3875021c28b6.png?height=628&pad_color=ffffff&v=1613714172&width=1200
layout: provider
modified: '2026-12-16'
name: FarmDrop
nav: Providers
network: true
overview: 'FarmDrop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Food Delivery, E-Commerce, and Local Food.


  FarmDrop''s developer surface includes authentication, signup flow, engineering blog, and 11 more developer resources.'
plans:
- name: FarmDrop Plans Pricing
  plan_count: 0
  slug: farmdrop-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: FarmDrop Rate Limits
  slug: farmdrop-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FarmDrop Authentication
  slug: farmdrop-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FarmDrop Domain Security
  slug: farmdrop-domain-security
  summary_line: TLSv1.3 · HSTS
slug: farmdrop
tags:
- Company
- Grocery
- Food Delivery
- E-Commerce
- Local Food
- United Kingdom
- Defunct
website: https://www.farmdrop.com/
---
