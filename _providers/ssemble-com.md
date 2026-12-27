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
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Ssemble's AI-powered video clipping service
  name: Ssemble API
  slug: ssemble-api
- baseURL: https://aiclipping.ssemble.com
  baseurl_source: declared
  description: 'Ssemble API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Ssemble API
  slug: ssemble-com-api
artifact_total: 16
asyncapis:
- description: ''
  name: Ssemble Com Webhooks
  slug: ssemble-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ssemble-com/capabilities/ssemble-com-capability-edges.yml
  title: Ssemble Business Capability Map
  type: CapabilityMap
  url: capabilities/ssemble-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/ssemble-com/rate-limits/ssemble-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ssemble-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ssemble-com/plans/ssemble-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ssemble-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ssemble-com/rules/ssemble-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ssemble-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ssemble-com/json-ld/ssemble-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ssemble-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ssemble-com/vocabulary/ssemble-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ssemble-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ssemble-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ssemble-com/asyncapi/ssemble-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ssemble-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ssemble-com/data-model/ssemble-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ssemble-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ssemble-com/authentication/ssemble-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ssemble-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ssemble-com/conformance/ssemble-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ssemble-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ssemble-com/llms/ssemble-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ssemble-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ssemble-com/well-known/ssemble-com-ssemble-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ssemble-com-ssemble-security.txt
- group: auth
  href: https://artifacts.apis.io/ssemble-com/well-known/ssemble-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ssemble-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ssemble-com/well-known/ssemble-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ssemble-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ssemble-com/hosts/ssemble-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ssemble-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ssemble-com/vendors/ssemble-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ssemble-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ssemble-com/packages/ssemble-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ssemble-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ssemble-com/packages/ssemble-com-packages.yml
  title: ''
  type: Packages
  url: packages/ssemble-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ssemble.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.ssemble.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ssemble.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ssemble.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ssemble.com/docs/getting-started/game-mode-split-screen-clips-for-gaming-streams
- group: auth
  href: https://artifacts.apis.io/ssemble-com/security/ssemble-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ssemble-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ssemble-com/security/ssemble-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ssemble-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ssemble.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ssemble.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ssemble.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.ssemble.com/blog
created: '2026-11-25'
description: Ssemble provides an AI-powered clip maker that transforms YouTube videos into short-form content for platforms like TikTok, Instagram Reels, and Shorts. Leveraging advanced machine learning, it automatically selects highlights, adds captions, and optimizes videos for virality. Trusted by over 3.4 million creators, Ssemble offers plans starting at $6 per month, catering to individual creators, agencies, and enterprises seeking scalable short video production.
image: https://cf.ssemble.com/ssemble-static-assets/ssemble_banner.png
json_schemas:
- name: GetPostsResponse
  property_count: 21
  slug: ssemble-com-get-posts-response
- name: GetShortsIdResponse
  property_count: 16
  slug: ssemble-com-get-shorts-id-response
- name: GetShortsIdStatusResponse
  property_count: 8
  slug: ssemble-com-get-shorts-id-status-response
- name: GetShortsResponse
  property_count: 14
  slug: ssemble-com-get-shorts-response
- name: GetTemplatesResponse
  property_count: 11
  slug: ssemble-com-get-templates-response
- name: PostShortsCreateRequest
  property_count: 37
  slug: ssemble-com-post-shorts-create-request
jsonld:
- class_count: 16
  name: Ssemble Com Context
  property_count: 77
  slug: ssemble-com-context
layout: provider
modified: '2026-11-25'
name: Ssemble
nav: Providers
network: true
overview: 'Ssemble is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Clip Maker, and Short-form.


  The Ssemble catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ssemble''s developer surface includes authentication, support, getting-started guide, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Ssemble Plans Pricing
  plan_count: 4
  slug: ssemble-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 11
  name: Ssemble Rate Limits
  slug: ssemble-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Ssemble API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: ssemble-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 43.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ssemble Authentication
  slug: ssemble-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Ssemble Domain Security
  slug: ssemble-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ssemble Vulnerability Disclosure
  slug: ssemble-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ssemble-com
tags:
- Company
- Artificial Intelligence
- Video
- Clip Maker
- Short-form
website: https://ssemble.com/
---
