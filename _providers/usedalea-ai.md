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
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Dalea AI's MCP (Machine Content Production) platform providing tools for brand strategy, content generation, video analysis, and performance metrics.
  name: Dalea MCP
  slug: dalea-mcp
- baseURL: https://app.usedalea.ai
  baseurl_source: declared
  description: Dalea AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Dalea AI API
  slug: usedalea-ai-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/usedalea-ai/rate-limits/usedalea-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usedalea-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usedalea-ai/plans/usedalea-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usedalea-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usedalea-ai/rules/usedalea-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/usedalea-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/usedalea-ai/json-ld/usedalea-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usedalea-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/usedalea-ai/vocabulary/usedalea-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usedalea-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usedalea-ai/data-model/usedalea-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usedalea-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/usedalea-ai/authentication/usedalea-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usedalea-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/usedalea-ai/conformance/usedalea-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usedalea-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usedalea-ai/llms/usedalea-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usedalea-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/usedalea-ai/well-known/usedalea-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usedalea-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usedalea-ai/hosts/usedalea-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usedalea-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usedalea-ai/vendors/usedalea-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usedalea-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.usedalea.ai/login?redirectTo=%2F
- group: auth
  href: https://artifacts.apis.io/usedalea-ai/security/usedalea-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usedalea-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usedalea.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://usedalea.ai/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://usedalea.ai/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://usedalea.ai/en
- group: company
  title: ''
  type: Blog
  url: https://usedalea.ai/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usedalea.ai/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usedalea.ai/en/terms
coverage:
  checked: '2026-11-27'
  detail: Provider documentation is HTML without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://usedalea.ai/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Dalea AI provides an AI-powered platform that helps creators generate Instagram and TikTok content quickly. It offers tools such as content strategy planning, AI script generation, automatic video editing, carousel creation, and viral video libraries. Users can input their profile and niche to receive personalized content plans, enabling them to produce and schedule posts in minutes, boosting engagement and growth across social media platforms.
image: https://usedalea.ai/dalea-og.png
json_schemas:
- name: PostApiMcpMcpRequest
  property_count: 4
  slug: usedalea-ai-post-api-mcp-mcp-request
- name: PostPExampleRequest
  property_count: 4
  slug: usedalea-ai-post-pexample-request
jsonld:
- class_count: 2
  name: Usedalea Ai Context
  property_count: 4
  slug: usedalea-ai-context
layout: provider
modified: '2026-11-27'
name: Dalea AI
nav: Providers
network: true
overview: 'Dalea AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Content Creation, Social Media, AI Tools, Instagram, and TikTok.


  The Dalea AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dalea AI''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 16 more developer resources.'
plans:
- name: Dalea AI Plans Pricing
  plan_count: 3
  slug: usedalea-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 28
  name: Dalea AI Rate Limits
  slug: usedalea-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Dalea AI API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: usedalea-ai-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 38.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 75.8
    catalog_earned_first_party: 24.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dalea AI Authentication
  slug: usedalea-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dalea AI Domain Security
  slug: usedalea-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usedalea-ai
tags:
- Content Creation
- Social Media
- AI Tools
- Instagram
- TikTok
- Video Editing
- Carousel Generator
- Profile Analysis
website: https://usedalea.ai/
---
