---
access_model:
  confidence: medium
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/meow-wolf/security/meow-wolf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meow-wolf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meow-wolf/security/meow-wolf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meow-wolf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meowwolf.com/
- group: company
  title: ''
  type: Blog
  url: https://meowwolf.com/blog
- group: operate
  title: ''
  type: Support
  url: https://meowwolf.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://meowwolf.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MeowWolf
- group: commercial
  title: ''
  type: Pricing
  url: https://tickets.meowwolf.com/
- group: start
  title: ''
  type: SignUp
  url: https://meowwolf.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meowwolf.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meowwolf.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/meow-wolf/llms/meow-wolf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meow-wolf-llms.txt
- group: agent
  href: https://artifacts.apis.io/meow-wolf/well-known/meow-wolf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meow-wolf-well-known.yml
- group: auth
  href: https://artifacts.apis.io/meow-wolf/well-known/meow-wolf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meow-wolf-security.txt
- group: build
  href: https://artifacts.apis.io/meow-wolf/packages/meow-wolf-packages.yml
  title: ''
  type: Packages
  url: packages/meow-wolf-packages.yml
- group: design
  href: https://artifacts.apis.io/meow-wolf/conformance/meow-wolf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meow-wolf-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/meow-wolf/plans/meow-wolf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meow-wolf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meow-wolf/rate-limits/meow-wolf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meow-wolf-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/meow-wolf/security/meow-wolf-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/meow-wolf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meow-wolf/authentication/meow-wolf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meow-wolf-authentication.yml
- group: other
  href: https://artifacts.apis.io/meow-wolf/well-known/meow-wolf-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/meow-wolf-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/meow-wolf/scopes/meow-wolf-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meow-wolf-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/meow-wolf/terms/meow-wolf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meow-wolf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meow-wolf/privacy/meow-wolf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meow-wolf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meow-wolf/eligibility/meow-wolf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meow-wolf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meow-wolf/ai-preferences/meow-wolf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meow-wolf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meow-wolf/data-license/meow-wolf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meow-wolf-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Meow Wolf is a location-based immersive-art attraction operator whose software ships only as end-user products (ticketing, a customer portal, a mobile app, a WooCommerce shop); api.meowwolf.com is a Postman Hosted Site custom domain that serves Postman's own "Not found" page with nothing published on it, and the only machine-readable contract anywhere on the estate is an undocumented Auth0 OpenID Connect discovery document at auth.meowwolf.com used for consumer sign-in.
  evidence:
  - status: 404
    url: https://api.meowwolf.com/
  - status: 200
    url: https://auth.meowwolf.com/.well-known/openid-configuration
  - status: 200
    url: https://meowwolf.com/llms.txt
  - status: 404
    url: https://meowwolf.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'Meow Wolf is an arts-production and entertainment company founded in Santa Fe, New Mexico that designs and operates large-scale immersive, interactive art exhibitions — House of Eternal Return (Santa Fe), Omega Mart (Las Vegas), Convergence Station (Denver), The Real Unreal (Grapevine, TX) and Radio Tave (Houston) — with further locations announced for Los Angeles and New York City. Around the exhibitions it runs a consumer ticketing platform, an online merchandise shop, a mobile companion app for iOS and Android, an arts foundation and an education program. It is a visitor-experience business rather than a software vendor: it operates no public developer program and publishes no API reference, OpenAPI, AsyncAPI, GraphQL SDL or Postman collection. Its public engineering output is an open-source GitHub organization of show-control, beacon and AMQP messaging tooling built for its own installations. The one genuine machine-readable contract on the estate is undocumented: auth.meowwolf.com,
  an Auth0 custom-domain tenant, serves a complete anonymous OpenID Connect / RFC 8414 discovery document and a live JWKS for consumer sign-in to the ticketing and portal apps.'
image: https://webassets.meowwolf.com/cdn.prod/5dad7a19f43e6f31a9e92718/5f80a2cc5d23e71099517470_MeowWolfTreehouse.jpg
layout: provider
modified: '2026-08-25'
name: Meow Wolf
nav: Providers
network: true
overview: 'Meow Wolf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Art, Entertainment, Immersive Experiences, and Event.


  Meow Wolf''s developer surface includes engineering blog, support, pricing, signup flow, authentication, and 22 more developer resources.'
plans:
- name: Meow Wolf Plans Pricing
  plan_count: 0
  slug: meow-wolf-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Meow Wolf Rate Limits
  slug: meow-wolf-rate-limits
scopes:
- name: Meow Wolf Scopes
  scope_count: 14
  slug: meow-wolf-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 21.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 25.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meow-wolf/meow-wolf-2026-09-02T150517.png
security:
- kind: authentication
  name: Meow Wolf Authentication
  slug: meow-wolf-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Meow Wolf Domain Security
  slug: meow-wolf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meow Wolf Vulnerability Disclosure
  slug: meow-wolf-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meow-wolf
tags:
- Company
- Art
- Entertainment
- Immersive Experiences
- Event
- Ticketing
- Museums
- Tourism
- Retail
- Mobile App
website: https://meowwolf.com/
---
