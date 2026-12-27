---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/openapi-com/well-known/openapi-com-openapi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openapi-com-openapi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/openapi-com/well-known/openapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openapi-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/openapi-com/authentication/openapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openapi-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/openapi-com/hosts/openapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openapi-com/vendors/openapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openapi.com/terms-conditions-openapi
- group: operate
  title: ''
  type: StatusPage
  url: https://openapi-com.statuspage.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.openapi.com/en-privacy-policy.html?domain=openapi.com
- group: company
  title: ''
  type: Newsroom
  url: https://openapi.com/press
- group: start
  title: ''
  type: Login
  url: https://console.openapi.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openapi/
- group: docs
  title: ''
  type: APIReference
  url: https://console.openapi.com/apis/trust/documentation
- group: auth
  href: https://artifacts.apis.io/openapi-com/security/openapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openapi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://openapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://openapi.com/blog
- group: operate
  title: ''
  type: Support
  url: https://openapi.com/contact-us
- group: other
  href: https://artifacts.apis.io/openapi-com/privacy/openapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openapi-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openapi/openapi-skills
coverage:
  checked: '2026-10-31'
  detail: The provider's homepage renders documentation via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://openapi.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Openapi SpA operates an API marketplace offering over 400 services across sectors such as AI, automotive, finance, real estate and more. The platform provides a unified developer portal, documentation, pricing, and partner programs, aiming to accelerate digital transformation for businesses worldwide.
image: https://openapi.com/assets/images/openapi-og-default.png
layout: provider
modified: '2026-10-30'
name: openapi-com
nav: Providers
network: true
overview: 'openapi-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include API Marketplace, B2B, Data Services, Integration, and OpenAPI.


  openapi-com''s developer surface includes authentication, API reference, pricing, engineering blog, support, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 24.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 60.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openapi-com/openapi-com-2026-11-03T140632.png
security:
- kind: authentication
  name: openapi-com Authentication
  slug: openapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: openapi-com Domain Security
  slug: openapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openapi-com
tags:
- API Marketplace
- B2B
- Data Services
- Integration
- OpenAPI
website: https://openapi.com/
---
