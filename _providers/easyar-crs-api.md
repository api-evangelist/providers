---
access_model:
  confidence: high
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST/HTTP API for cloud image recognition: target management endpoints (/targets/, /target/<id>, /grade/detection/, /ping) and a recognition endpoint (/search), plus a token exchange service. Uses per'
  name: EasyAR CRS Web Service API
  slug: easyar-crs-web-service-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.easyar.com
- group: auth
  href: https://artifacts.apis.io/easyar-crs-api/security/easyar-crs-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyar-crs-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/easyar-crs-api/authentication/easyar-crs-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easyar-crs-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/easyar-crs-api/errors/easyar-crs-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easyar-crs-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/easyar-crs-api/conventions/easyar-crs-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/easyar-crs-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/easyar-crs-api/lifecycle/easyar-crs-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easyar-crs-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/easyar-crs-api/conformance/easyar-crs-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easyar-crs-api-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/easyar-crs-api/plans/easyar-crs-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easyar-crs-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/easyar-crs-api/rate-limits/easyar-crs-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/easyar-crs-api-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/easyar-crs-api/packages/easyar-crs-api-packages.yml
  title: ''
  type: Packages
  url: packages/easyar-crs-api-packages.yml
- group: build
  href: https://artifacts.apis.io/easyar-crs-api/packages/easyar-crs-api-packages.yml
  title: ''
  type: SDKs
  url: packages/easyar-crs-api-packages.yml
- group: agent
  href: https://artifacts.apis.io/easyar-crs-api/mcp/easyar-crs-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/easyar-crs-api-mcp.yml
- group: agent
  href: https://artifacts.apis.io/easyar-crs-api/llms/easyar-crs-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyar-crs-api-llms.txt
- group: design
  href: https://artifacts.apis.io/easyar-crs-api/data-model/easyar-crs-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easyar-crs-api-data-model.yml
- group: operate
  title: ''
  type: Support
  url: https://www.easyar.com/view/support.html
- group: company
  title: ''
  type: Blog
  url: https://www.easyar.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EasyAR
- group: commercial
  title: ''
  type: Pricing
  url: https://www.easyar.com/price.html
- group: start
  title: ''
  type: SignUp
  url: https://www.easyar.com/view/signup.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easyar.com/view/developerAgreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easyar.com/view/privacyPolicy.html
- group: other
  href: https://artifacts.apis.io/easyar-crs-api/privacy/easyar-crs-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/easyar-crs-api-privacy-policy.yml
created: '2026-07-18'
description: EasyAR CRS (Cloud Recognition Service) is a cloud image-recognition solution that lets developers manage up to 100K image-targets online and recognize them from camera key-frames. It provides HTTP web-service APIs for target management and recognition, with request-signing/token authentication on per-instance regional base URLs.
image: https://www.easyar.com/static/image/logo.png
layout: provider
mcp_servers:
- description: ''
  name: EasyAR CRS API MCP Server
  slug: easyar-crs-api-mcp-yml
modified: '2026-09-03'
name: EasyAR CRS API
nav: Providers
network: true
overview: 'EasyAR CRS API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Augmented Reality, AR Sdk, Cloud Recognition, Image Recognition, and Spatial Computing.


  EasyAR CRS API''s developer surface includes authentication, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: EasyAR CRS API Plans Pricing
  plan_count: 3
  slug: easyar-crs-api-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: EasyAR CRS API Rate Limits
  slug: easyar-crs-api-rate-limits
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 32.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 32.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/easyar-crs-api/easyar-crs-api-2026-07-25T212712.png
security:
- kind: authentication
  name: EasyAR CRS API Authentication
  slug: easyar-crs-api-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EasyAR CRS API Domain Security
  slug: easyar-crs-api-domain-security
  summary_line: TLSv1.3
slug: easyar-crs-api
tags:
- Augmented Reality
- AR Sdk
- Cloud Recognition
- Image Recognition
- Spatial Computing
- Visual Positioning
- Computer Vision
- Developer Tools
website: https://www.easyar.com
---
