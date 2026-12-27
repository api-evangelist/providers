---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    mcp_server: platform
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://nimanow.com/blogs/blog.atom
- group: auth
  href: https://artifacts.apis.io/nimasensor/security/nimasensor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimasensor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nimanow.com
- group: company
  title: ''
  type: Blog
  url: https://nimanow.com/blogs/blog
- group: operate
  title: ''
  type: Support
  url: https://nimanow.com/pages/faqs
- group: start
  title: ''
  type: Login
  url: https://nimanow.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nimanow.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nimanow.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/nimasensor/well-known/nimasensor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nimasensor-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nimasensor/llms/nimasensor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimasensor-llms.txt
- group: auth
  href: https://artifacts.apis.io/nimasensor/authentication/nimasensor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimasensor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nimasensor/scopes/nimasensor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nimasensor-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/nimasensor/terms/nimasensor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nimasensor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nimasensor/privacy/nimasensor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nimasensor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nimasensor/eligibility/nimasensor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nimasensor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nimasensor/ai-preferences/nimasensor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nimasensor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nimasensor/data-license/nimasensor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nimasensor-data-license.yml
created: '2026-07-17'
description: NIMA (originally 6SensorLabs, founded by MIT alumni Shireen Yates and Scott Sundvor) makes a portable, consumer-use gluten detection sensor for people living with celiac disease and gluten sensitivity. A pea-sized food sample is loaded into a single-use capsule, inserted into the handheld NIMA Sensor, and returns a clear result in about three minutes, detecting gluten down to 10 ppm. The product relaunched in 2025-2026 with investment from RA Capital Management, pairing a next-generation sensor with newly engineered test capsules and the NIMA Now app. NIMA is a consumer hardware and e-commerce company (storefront hosted on Shopify), not a developer-API provider - it exposes no first-party public developer API. It is tracked in the API Evangelist network as a portfolio company of Uncork Capital.
image: https://nimanow.com/cdn/shop/files/BMC00138-Edit-Edit_6c2e82b0-d6ef-401f-87c0-d8e28987afae.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at nimanow.com over HTTP; 13 tools listed.
  name: NimaSensor MCP Server
  slug: nimasensor
modified: '2026-10-06'
name: NimaSensor
nav: Providers
network: true
overview: 'NimaSensor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Consumer Hardware, Food Safety, and Gluten.


  NimaSensor''s developer surface includes engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 7
scopes:
- name: NimaSensor Scopes
  scope_count: 4
  slug: nimasensor-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.27
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 19.3
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nimasensor/nimasensor-2026-08-07T185314.png
security:
- kind: authentication
  name: NimaSensor Authentication
  slug: nimasensor-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: NimaSensor Domain Security
  slug: nimasensor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nimasensor
tags:
- Company
- Health
- Consumer Hardware
- Food Safety
- Gluten
- Celiac
- E-Commerce
- IoT
website: https://nimanow.com
---
