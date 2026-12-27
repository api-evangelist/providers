---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Raspberry AI platform, documented at the developer portal. No machine‑readable contract could be located; the docs are JavaScript‑rendered and not parsable.
  name: Raspberry AI API
  slug: raspberry-ai-api-2
- description: Raspberry Ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Raspberry Ai API
  slug: raspberry-ai-api
artifact_total: 15
asyncapis:
- description: ''
  name: Raspberry Ai Webhooks
  slug: raspberry-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/raspberry-ai/plans/raspberry-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/raspberry-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/raspberry-ai/rules/raspberry-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/raspberry-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/raspberry-ai/json-ld/raspberry-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/raspberry-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/raspberry-ai/vocabulary/raspberry-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/raspberry-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/raspberry-ai/asyncapi/raspberry-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/raspberry-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/raspberry-ai/data-model/raspberry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/raspberry-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/raspberry-ai/conventions/raspberry-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/raspberry-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/raspberry-ai/conventions/raspberry-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/raspberry-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/raspberry-ai/authentication/raspberry-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/raspberry-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/raspberry-ai/conformance/raspberry-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raspberry-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/raspberry-ai/well-known/raspberry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raspberry-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/raspberry-ai/hosts/raspberry-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raspberry-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/raspberry-ai/vendors/raspberry-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raspberry-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raspberry.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.raspberry.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raspberry.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.raspberry.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.raspberry.ai/press
- group: company
  title: ''
  type: Blog
  url: https://www.raspberry.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.useraspberry.com/#description/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.raspberry.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.useraspberry.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.useraspberry.com/
- group: auth
  href: https://artifacts.apis.io/raspberry-ai/security/raspberry-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/raspberry-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/raspberry-ai/security/raspberry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raspberry-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raspberry.ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.raspberry.ai/mcp
  - status: 401
    url: https://app.raspberry.ai/api/graphql
  - status: 401
    url: https://app.raspberry.ai/api/mcp
  - status: 200
    url: https://raspberry.ai
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Raspberry AI provides an agentic product creation platform for retail and fashion brands. It uses AI agents to help designers generate concepts, 3D avatars, photorealistic renders, prints, graphics, and tech packs across apparel, accessories, footwear, jewelry, and other categories. The platform integrates with design, PLM, and commerce tools, offering credit‑based pricing and a help center for creators. Raspberry AI aims to accelerate product development, reduce waste, and streamline workflows for modern fashion enterprises.
image: https://www.raspberry.ai/media/og/raspberry-ai-share-v2.jpg
json_schemas:
- name: GetApiExternalV1HelloResponse
  property_count: 6
  slug: raspberry-ai-get-api-external-v1-hello-response
- name: PostApiExternalV1GenerationsLifestyleEstimateRequest
  property_count: 2
  slug: raspberry-ai-post-api-external-v1-generations-lifestyle-estimate-request
- name: PostApiExternalV1GenerationsLifestyleRequest
  property_count: 2
  slug: raspberry-ai-post-api-external-v1-generations-lifestyle-request
- name: PostApiExternalV1GenerationsProductEstimateRequest
  property_count: 2
  slug: raspberry-ai-post-api-external-v1-generations-product-estimate-request
- name: PostApiExternalV1GenerationsSketchToRenderRequest
  property_count: 4
  slug: raspberry-ai-post-api-external-v1-generations-sketch-to-render-request
- name: PostSPngRequest
  property_count: 5
  slug: raspberry-ai-post-spng-request
jsonld:
- class_count: 9
  name: Raspberry Ai Context
  property_count: 11
  slug: raspberry-ai-context
layout: provider
modified: '2026-12-17'
name: Raspberry Ai
nav: Providers
network: true
overview: 'Raspberry Ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Retail, Fashion, Product Design, and Platform.


  The Raspberry Ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Raspberry Ai''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: Raspberry Ai Plans Pricing
  plan_count: 5
  slug: raspberry-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Raspberry Ai API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 3
  slug: raspberry-ai-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 41.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 51.2
    discoverability: 58.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Raspberry Ai Authentication
  slug: raspberry-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Raspberry Ai Domain Security
  slug: raspberry-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Raspberry Ai Trust Center
  slug: raspberry-ai-trust-center
  summary_line: trust center published
slug: raspberry-ai
tags:
- Artificial Intelligence
- Retail
- Fashion
- Product Design
- Platform
website: https://raspberry.ai
---
