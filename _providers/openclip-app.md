---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: true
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
  score: 36.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documented at OpenClip developer docs.
  name: OpenClip API
  slug: openclip-api
- description: 'OpenClip API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OpenClip API
  slug: openclip-app-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/openclip-app/plans/openclip-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openclip-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openclip-app/rules/openclip-app-rules.yml
  title: ''
  type: Spectral
  url: rules/openclip-app-rules.yml
- group: design
  href: https://artifacts.apis.io/openclip-app/json-ld/openclip-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openclip-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/openclip-app/vocabulary/openclip-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openclip-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openclip-app/data-model/openclip-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openclip-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/openclip-app/security/openclip-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openclip-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/openclip-app/conformance/openclip-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openclip-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openclip-app/llms/openclip-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openclip-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/openclip-app/well-known/openclip-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openclip-app-security.txt
- group: agent
  href: https://artifacts.apis.io/openclip-app/well-known/openclip-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openclip-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/openclip-app/hosts/openclip-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openclip-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/openclip-app/vendors/openclip-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openclip-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openclip.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openclip.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://openclip.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://openclip.app/docs
- group: company
  title: ''
  type: Blog
  url: https://openclip.app/blog
- group: start
  title: ''
  type: SignUp
  url: https://openclip.app/register
- group: start
  title: ''
  type: GettingStarted
  url: https://openclip.app/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/openclip-app/security/openclip-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openclip-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openclip-app/security/openclip-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openclip-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openclip.app/
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files publicly available.
  evidence:
  - status: 200
    url: https://openclip.app/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OpenClip is an AI-powered video editing platform that transforms long-form video content into short, shareable clips for social media. It offers tools for automatic clipping, captioning, format conversion, and background removal, supporting platforms like TikTok, Instagram Reels, YouTube Shorts, and LinkedIn. Creators can upload up to 12 hours of footage, receive AI-generated highlights, and schedule posts across multiple channels, with free trial access and scalable pricing plans for creators of all sizes.
image: https://openclip.app/images/tools/tools-v2.png
json_schemas:
- name: GetVideosJobidViralMomentsResponse
  property_count: 1
  slug: openclip-app-get-videos-jobid-viral-moments-response
- name: PostVideosRequest
  property_count: 7
  slug: openclip-app-post-videos-request
- name: PostVideosResponse
  property_count: 1
  slug: openclip-app-post-videos-response
- name: PostViralMomentsIdRenderRequest
  property_count: 2
  slug: openclip-app-post-viral-moments-id-render-request
- name: PostViralMomentsIdRenderResponse
  property_count: 1
  slug: openclip-app-post-viral-moments-id-render-response
jsonld:
- class_count: 5
  name: Openclip App Context
  property_count: 11
  slug: openclip-app-context
layout: provider
modified: '2026-11-19'
name: OpenClip
nav: Providers
network: true
overview: 'OpenClip is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Editing, Content Creation, and Social Media.


  The OpenClip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenClip''s developer surface includes pricing, documentation, engineering blog, signup flow, getting-started guide, and 17 more developer resources.'
plans:
- name: OpenClip Plans Pricing
  plan_count: 3
  slug: openclip-app-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: OpenClip API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: openclip-app-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 34.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenClip Domain Security
  slug: openclip-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenClip Vulnerability Disclosure
  slug: openclip-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openclip-app
tags:
- Company
- Artificial Intelligence
- Video Editing
- Content Creation
- Social Media
website: https://openclip.app/
---
