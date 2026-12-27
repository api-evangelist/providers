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
    agentic_commerce: platform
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Minor Figures product and account data
  name: Minor Figures API
  slug: minor-figures-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/minor-figures/llms/minor-figures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minor-figures-llms.txt
- group: agent
  href: https://artifacts.apis.io/minor-figures/well-known/minor-figures-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minor-figures-well-known.yml
- group: other
  href: https://artifacts.apis.io/minor-figures/hosts/minor-figures-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minor-figures-hosts.yml
- group: other
  href: https://artifacts.apis.io/minor-figures/vendors/minor-figures-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minor-figures-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minorfigures.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minorfigures.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://minorfigures.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://minorfigures.com/a/account/login
- group: auth
  href: https://artifacts.apis.io/minor-figures/security/minor-figures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minor-figures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minorfigures.com
created: '2026-12-16'
description: Minor Figures is a food and beverage company that creates plant‑based dairy alternatives, including oat milks, coffee creamers, and protein powders. Their mission is to provide sustainable, nutritious products that reduce reliance on animal agriculture while delivering great taste. The company sells directly to consumers via its online store and partners with retailers worldwide. They also offer subscription services for regular deliveries and share impact reports about their environmental initiatives.
image: http://minorfigures.com/cdn/shop/files/MINOR_FIGRUES.jpg?v=1678045809
layout: provider
modified: '2026-12-16'
name: Minor Figures
nav: Providers
network: true
overview: Minor Figures is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Beverages, Plant-Based, and Oat Milk.
random_paper: 31
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 13.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Minor Figures Domain Security
  slug: minor-figures-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: minor-figures
tags:
- Company
- Food
- Beverages
- Plant-Based
- Oat Milk
- Subscription
website: https://minorfigures.com
---
