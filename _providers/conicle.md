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
api_count: 1
apis:
- description: Conicle provides a corporate learning platform but does not expose a public developer API.
  name: Conicle API
  slug: conicle-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/conicle/hosts/conicle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/conicle-hosts.yml
- group: build
  href: https://artifacts.apis.io/conicle/integrations/conicle-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/conicle-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/conicle/vendors/conicle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/conicle-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conicle.com/verse/term/terms-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://conicle.com/verse/news
- group: other
  title: ''
  type: Leadership
  url: https://conicle.com/verse/skills/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.conicle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conicle
- group: company
  title: ''
  type: Website
  url: https://conicle.com
- group: start
  title: ''
  type: Portal
  url: https://conicle.com/business
- group: company
  title: ''
  type: Blog
  url: https://conicle.com/business/community/blogs
- group: operate
  title: ''
  type: Support
  url: https://conicle.com/business/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://conicle.com/business/community
- group: start
  title: ''
  type: Login
  url: https://conicle.com/business/space/login
- group: start
  title: ''
  type: SignUp
  url: https://conicle.com/business/request-demo
- group: commercial
  title: ''
  type: Pricing
  url: https://conicle.com/verse/subscription
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conicle.com/business/privacy-policy
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/conicleinc/
- group: design
  href: https://artifacts.apis.io/conicle/components/conicle-components.yml
  title: ''
  type: Components
  url: components/conicle-components.yml
- group: auth
  href: https://artifacts.apis.io/conicle/security/conicle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conicle-domain-security.yml
- group: other
  href: https://artifacts.apis.io/conicle/privacy/conicle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conicle-privacy-policy.yml
coverage:
  checked: '2026-12-19'
  detail: Developer portal redirects to a login page and renders only after authentication, providing no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://developers.conicle.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Conicle is a Thai education-technology company founded in 2014 and headquartered in Bangkok that offers an all-in-one corporate learning platform (ConicleX) letting organizations build, assign, and track online courses, in-house training, and skill-development pathways for their employees. The cloud-based learning management system serves more than 50 leading enterprises — including Honda, Coca-Cola, Unilever, McDonald's, Sansiri, and The Mall — and over one million learners across the banking, retail, healthcare, energy, insurance, and consumer-product sectors. Conicle has raised Series A funding led by InVent (the corporate venture arm of Intouch Holdings), with backing from 500 Global and Stormbreaker Ventures. Conicle publishes a shared design-system web-components library used across its properties but does not currently expose a public developer API.
image: https://conicle.com/images/logo/conicle-og.png
layout: provider
modified: '2026-07-18'
name: Conicle
nav: Providers
network: true
overview: 'Conicle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, LMS, Corporate Training, and E-Learning.


  Conicle''s developer surface includes documentation, developer portal, engineering blog, support, signup flow, pricing, and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 19.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 60.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conicle/conicle-2026-07-25T210301.png
security:
- kind: domain-security
  name: Conicle Domain Security
  slug: conicle-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: conicle
tags:
- Company
- EdTech
- LMS
- Corporate Training
- E-Learning
- Design Systems
- Thailand
website: https://conicle.com
---
