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
  href: https://artifacts.apis.io/finaeo/security/finaeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finaeo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finaeo.com/
- group: start
  title: ''
  type: Login
  url: https://www.finaeo.com/login/
- group: start
  title: ''
  type: SignUp
  url: https://www.finaeo.com/signup/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.finaeo.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.finaeo.com/blog/
- group: auth
  title: ''
  type: Security
  url: https://www.finaeo.com/security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finaeo.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finaeo.com/privacy-policy/
- group: other
  title: ''
  type: Marketplace
  url: https://www.finaeo.com/marketplace/
- group: start
  title: ''
  type: ClientPortal
  url: https://www.finaeo.com/client-portal/
- group: operate
  title: ''
  type: Support
  url: https://www.finaeo.com/contactus/
- group: start
  title: ''
  type: Demo
  url: https://www.finaeo.com/book-a-demo/
- group: operate
  title: ''
  type: ContactSales
  url: https://www.finaeo.com/contact-sales/
- group: learn
  title: ''
  type: Tutorials
  url: https://www.finaeo.com/tutorials/
- group: company
  title: ''
  type: About
  url: https://www.finaeo.com/who-we-are/
- group: company
  title: ''
  type: Newsroom
  url: https://www.finaeo.com/who-we-are/newsroom/
- group: other
  title: ''
  type: WhitePapers
  url: https://www.finaeo.com/white-papers/
- group: learn
  title: ''
  type: Videos
  url: https://www.finaeo.com/videos/
- group: agent
  href: https://artifacts.apis.io/finaeo/llms/finaeo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finaeo-llms.txt
- group: build
  href: https://artifacts.apis.io/finaeo/packages/finaeo-packages.yml
  title: ''
  type: Packages
  url: packages/finaeo-packages.yml
- group: design
  href: https://artifacts.apis.io/finaeo/conformance/finaeo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finaeo-conformance.yml
- group: design
  href: https://artifacts.apis.io/finaeo/lifecycle/finaeo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finaeo-lifecycle.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinaeoInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/finaeo
- group: company
  title: ''
  type: X (Twitter)
  url: https://twitter.com/finaeohq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCe3BqBc3dM93Nr7irYMkFEw
created: '2026-07-25'
description: Finaeo Inc. is a Toronto-based Canadian insurtech operating a digital marketplace that connects life insurance carriers, independent brokers and their clients. Its platform gives independent life brokers a product marketplace across carriers and hundreds of products, side-by-side product comparison and quoting, a place-a-policy checkout flow with selected carriers, a white-labeled client portal with digital onboarding and custom Financial Needs Assessments, contact and document management, broker landing pages, and team and distributor white-label offerings. Its home market is Canada, with expansion into the United States through IMO and broker-agency partnerships. Line of business is life insurance distribution — Finaeo is a distribution and agency technology vendor, not a risk carrier. Its API posture is honestly one of absence — Finaeo publishes no public developer portal, no API reference, no downloadable OpenAPI or Swagger, and no SDK. No developer, docs or api subdomain
  resolves in DNS, and a sweep of 2,840 archived first-party URLs turns up no developer surface at all. Finaeo's own carrier marketing explicitly positions its integration story against APIs, describing a "no-code toolkit to digitize products, configure applications, and launch custom workflows" that works "without the need for bulky APIs." The only documented carrier integration is a bilateral, partner-negotiated data handoff (Empire Life Fast & Full Life Application, 2021). Everything else sits behind a broker login or a book-a-demo form, making Finaeo a partner-gated, no-public-API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Finaeo
nav: Providers
network: true
overview: 'Finaeo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Life Insurance, Insurtech, and Brokerage.


  Finaeo''s developer surface includes signup flow, pricing, engineering blog, support, YouTube channel, and 22 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 16.6
      score: 15.8
      weight: 0.15
    base: 18.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finaeo Domain Security
  slug: finaeo-domain-security
  summary_line: TLSv1.3
slug: finaeo
tags:
- Insurance
- Canada
- Life Insurance
- Insurtech
- Brokerage
- Agency Management
- Marketplace
- Distribution
- Quoting
- Policy Administration
website: https://www.finaeo.com/
---
