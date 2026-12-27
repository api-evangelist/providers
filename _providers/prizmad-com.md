---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Prizmad Agentic Access
  operation_count: 7
  slug: prizmad-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://prizmad.com
  baseurl_source: declared
  description: The Avatars API from Prizmad — 1 operation(s) for avatars.
  name: Prizmad Avatars API
  slug: prizmad-com-avatars-api
- baseURL: https://prizmad.com
  baseurl_source: declared
  description: The Templates API from Prizmad — 1 operation(s) for templates.
  name: Prizmad Templates API
  slug: prizmad-com-templates-api
- baseURL: https://prizmad.com
  baseurl_source: declared
  description: The Upload API from Prizmad — 1 operation(s) for upload.
  name: Prizmad Upload API
  slug: prizmad-com-upload-api
- baseURL: https://prizmad.com
  baseurl_source: declared
  description: The Videos API from Prizmad — 4 operation(s) for videos.
  name: Prizmad Videos API
  slug: prizmad-com-videos-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/prizmad-com/capabilities/prizmad-com-capability-edges.yml
  title: Prizmad Business Capability Map
  type: CapabilityMap
  url: capabilities/prizmad-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prizmad-com/agentic-access/prizmad-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prizmad-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prizmad-com/plans/prizmad-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prizmad-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prizmad-com/rules/prizmad-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prizmad-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prizmad-com/json-ld/prizmad-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prizmad-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/prizmad-com/vocabulary/prizmad-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prizmad-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prizmad-com/data-model/prizmad-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prizmad-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/prizmad-com/errors/prizmad-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prizmad-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prizmad-com/conformance/prizmad-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prizmad-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prizmad-com/llms/prizmad-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prizmad-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/prizmad-com/well-known/prizmad-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prizmad-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prizmad-com/hosts/prizmad-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prizmad-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prizmad-com/vendors/prizmad-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prizmad-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prizmad.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prizmad.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://prizmad.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prizmad
- group: docs
  title: ''
  type: Documentation
  url: https://prizmad.com/guides
- group: company
  title: ''
  type: Blog
  url: https://prizmad.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://prizmad.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/prizmad-com/scopes/prizmad-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prizmad-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/prizmad-com/authentication/prizmad-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prizmad-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prizmad-com/security/prizmad-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prizmad-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prizmad.com/
created: '2026-11-21'
description: Prizmad is an AI-powered video ad generation platform that creates user‑generated‑content style advertisements for e‑commerce brands. Using AI avatars, synthetic voiceovers and automated editing, it transforms product links into short TikTok, Reels and Shorts videos in minutes, offering commercial rights, multi‑language support, and scalable pricing plans for marketers and agencies.
image: https://prizmad.com/og-banner.png
json_schemas:
- name: Avatar
  property_count: 7
  slug: prizmad-com-avatar
- name: BatchVideoRequest
  property_count: 2
  slug: prizmad-com-batch-video-request
- name: BatchVideoResponse
  property_count: 6
  slug: prizmad-com-batch-video-response
- name: CreateVideoRequest
  property_count: 16
  slug: prizmad-com-create-video-request
- name: Template
  property_count: 8
  slug: prizmad-com-template
- name: VideoStatus
  property_count: 9
  slug: prizmad-com-video-status
jsonld:
- class_count: 8
  name: Prizmad Com Context
  property_count: 47
  slug: prizmad-com-context
layout: provider
modified: '2026-11-21'
name: Prizmad
nav: Providers
network: true
overview: 'Prizmad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Avatars API, Templates API, Upload API, and 1 more. Tagged areas include Artificial Intelligence, Video Ads, E-Commerce, Marketing, and Automation.


  The Prizmad catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prizmad''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 19 more developer resources.'
plans:
- name: Prizmad Plans Pricing
  plan_count: 4
  slug: prizmad-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Prizmad API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: prizmad-com-rules
scopes:
- name: Prizmad Scopes
  scope_count: 2
  slug: prizmad-com-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.06
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prizmad Authentication
  slug: prizmad-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Prizmad Domain Security
  slug: prizmad-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prizmad-com
tags:
- Artificial Intelligence
- Video Ads
- E-Commerce
- Marketing
- Automation
website: https://prizmad.com/
---
