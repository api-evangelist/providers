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
- description: GraphQL API providing access to Hello Soju data and operations.
  name: Hello Soju GraphQL API
  slug: hello-soju-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hello-soju/llms/hello-soju-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hello-soju-llms.txt
- group: agent
  href: https://artifacts.apis.io/hello-soju/well-known/hello-soju-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hello-soju-well-known.yml
- group: other
  href: https://artifacts.apis.io/hello-soju/hosts/hello-soju-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hello-soju-hosts.yml
- group: other
  href: https://artifacts.apis.io/hello-soju/vendors/hello-soju-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hello-soju-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hello-soju/security/hello-soju-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hello-soju-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellosoju.com/
- group: company
  title: ''
  type: Blog
  url: https://hellosoju.com/blogs/buzz
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellosoju.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellosoju.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://hellosoju.com/pages/contact-us
- group: company
  title: ''
  type: About
  url: https://hellosoju.com/pages/about-us
created: '2026-12-03'
description: Hello Soju LLC is an award‑winning premium soju brand based in Venice, California. The company offers a range of flavored and classic soju spirits, sells merchandise, and runs an online store. It positions itself as a modern take on the traditional Korean distilled spirit, emphasizing culture, style, and celebration. The brand also operates a blog with cocktail recipes and community content, and provides contact, shipping, privacy, and terms information on its website.
image: http://hellosoju.com/cdn/shop/files/preview.jpg?v=1777929417
layout: provider
modified: '2026-12-03'
name: Hello Soju
nav: Providers
network: true
overview: 'Hello Soju is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Alcohol, Beverages, E-Commerce, and Korean.


  Hello Soju''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hello-soju/hello-soju-2026-12-08T214251.png
security:
- kind: domain-security
  name: Hello Soju Domain Security
  slug: hello-soju-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hello-soju
tags:
- Company
- Alcohol
- Beverages
- E-Commerce
- Korean
- Premium
website: https://hellosoju.com/
---
