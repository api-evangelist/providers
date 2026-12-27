---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.applydesign.io
  baseurl_source: declared
  description: 'The Apply Design public API gives programmatic access to the virtual staging platform: create and list properties, upload space images (2D or 360) with optional furniture removal and auto staging, che'
  name: Apply Design API
  slug: apply-design-api
artifact_total: 15
asyncapis:
- description: ''
  name: Apply Design Webhooks
  slug: apply-design-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/apply-design/rate-limits/apply-design-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apply-design-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apply-design/plans/apply-design-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apply-design-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apply-design/rules/apply-design-rules.yml
  title: ''
  type: Spectral
  url: rules/apply-design-rules.yml
- group: design
  href: https://artifacts.apis.io/apply-design/json-ld/apply-design-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apply-design-context.jsonld
- group: design
  href: https://artifacts.apis.io/apply-design/vocabulary/apply-design-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apply-design-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/apply-design/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apply-design/asyncapi/apply-design-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apply-design-webhooks.yml
- group: design
  href: https://artifacts.apis.io/apply-design/data-model/apply-design-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apply-design-data-model.yml
- group: design
  href: https://artifacts.apis.io/apply-design/conventions/apply-design-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apply-design-conventions.yml
- group: start
  href: https://artifacts.apis.io/apply-design/sandbox/apply-design-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/apply-design-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/apply-design/authentication/apply-design-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apply-design-authentication.yml
- group: design
  href: https://artifacts.apis.io/apply-design/lifecycle/apply-design-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apply-design-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apply-design/errors/apply-design-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apply-design-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apply-design/conformance/apply-design-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apply-design-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apply-design/llms/apply-design-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apply-design-llms.txt
- group: other
  href: https://artifacts.apis.io/apply-design/hosts/apply-design-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apply-design-hosts.yml
- group: other
  href: https://artifacts.apis.io/apply-design/vendors/apply-design-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apply-design-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.applydesign.io/
- group: auth
  href: https://artifacts.apis.io/apply-design/security/apply-design-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apply-design-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.applydesign.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.applydesign.io/getting-started/cxjrDR5n3a1rjdQagE1BHp/getting-started/cDXK7G5iYLQGMt67AUN7YW
- group: docs
  title: ''
  type: APIReference
  url: https://docs.applydesign.io/diving-in/5ERdQ4YQd2esoXgHzo9kqU/endpoints/n9ac4tYhUDnLEcZF1P1WPM
- group: commercial
  title: ''
  type: Pricing
  url: https://www.applydesign.io/our-pricing
- group: operate
  title: ''
  type: Support
  url: https://support.applydesign.io/
- group: company
  title: ''
  type: Blog
  url: https://www.applydesign.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.applydesign.io/mode?=signup
- group: start
  title: ''
  type: Login
  url: https://app.applydesign.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.applydesign.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.applydesign.io/pp
- group: company
  title: ''
  type: LinkedIn
  url: https://il.linkedin.com/company/applydesign
created: '2026-12-09'
description: 'Apply Design (Apply Design Inc.) is an AI virtual staging platform for real estate professionals: it turns photos of empty or occupied rooms into photorealistic, furnished images with automatic furniture removal, one-click auto staging, a drag-and-drop DIY editor and 360-degree image support, paid for with prepaid Apply Coins. Its public REST API at api.applydesign.io, authenticated with an X-API-Key header, lets customers create properties, upload images for staging and auto staging, poll processing and render status, read room types, styles and furniture bundles, check the coin balance and generate shareable guest links, with webhooks for upload completion.'
image: https://cdn.prod.website-files.com/63ada8b4f5bff012b86ab121/63d785d362eaa3c666bb917d_Artboard%201%20copy%2010%403x%20(1)%20(1).png
json_schemas:
- name: GetV1AccountCoinCountResponse
  property_count: 1
  slug: apply-design-get-v1-account-coin-count-response
- name: GetV1ImagesProcessingStatusResponse
  property_count: 1
  slug: apply-design-get-v1-images-processing-status-response
- name: GetV1ImagesRenderStatusResponse
  property_count: 3
  slug: apply-design-get-v1-images-render-status-response
- name: GetV1ImagesRendersResponse
  property_count: 6
  slug: apply-design-get-v1-images-renders-response
- name: GetV1ImagesRoomTypesResponse
  property_count: 2
  slug: apply-design-get-v1-images-room-types-response
- name: GetV1PropertiesResponse
  property_count: 2
  slug: apply-design-get-v1-properties-response
jsonld:
- class_count: 7
  name: Apply Design Context
  property_count: 8
  slug: apply-design-context
layout: provider
modified: '2026-12-09'
name: Apply Design
nav: Providers
network: true
overview: 'Apply Design is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Staging, Real Estate, Artificial Intelligence, Interior Design, and Furniture Removal.


  The Apply Design catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Apply Design''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, pricing, support, and 23 more developer resources.'
plans:
- name: Apply Design Plans Pricing
  plan_count: 3
  slug: apply-design-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Apply Design Rate Limits
  slug: apply-design-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Apply Design API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: apply-design-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 44.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.14
  coverage:
    artifact_dirs: 27
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 32.2
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 45.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Apply Design Authentication
  slug: apply-design-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Apply Design Domain Security
  slug: apply-design-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: track-staging-renders
  slug: apply-design-track-staging-renders
  url: https://artifacts.apis.io/apply-design/skills/apply-design-track-staging-renders.md
slug: apply-design
tags:
- Virtual Staging
- Real Estate
- Artificial Intelligence
- Interior Design
- Furniture Removal
- Image Processing
- PropTech
website: https://www.applydesign.io/
---
