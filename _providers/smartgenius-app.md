---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for SmartGenius platform providing content creation and scheduling endpoints.
  name: SmartGenius API
  slug: smartgenius-api
- baseURL: https://api.smartgenius.app
  baseurl_source: declared
  description: 'SmartGenius API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SmartGenius API
  slug: smartgenius-app-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/smartgenius-app/rules/smartgenius-app-rules.yml
  title: ''
  type: Spectral
  url: rules/smartgenius-app-rules.yml
- group: design
  href: https://artifacts.apis.io/smartgenius-app/json-ld/smartgenius-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smartgenius-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/smartgenius-app/vocabulary/smartgenius-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smartgenius-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smartgenius-app/data-model/smartgenius-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smartgenius-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/smartgenius-app/conformance/smartgenius-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartgenius-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smartgenius-app/llms/smartgenius-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartgenius-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/smartgenius-app/well-known/smartgenius-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartgenius-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartgenius-app/hosts/smartgenius-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smartgenius-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartgenius-app/vendors/smartgenius-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smartgenius-app-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.smartgenius.app/
- group: auth
  href: https://artifacts.apis.io/smartgenius-app/security/smartgenius-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartgenius-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartgenius.app/
- group: docs
  title: ''
  type: Documentation
  url: https://smartgenius.app/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartgenius.app/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartgenius.app/privacidade
- group: operate
  title: ''
  type: Support
  url: https://my.smartgenius.app/login?lang=pt-BR
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract found despite public documentation.
  evidence:
  - status: 404
    url: https://api.smartgenius.app/openapi.json
  - status: 401
    url: https://api.smartgenius.app/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SmartGenius is a social media automation platform that creates and schedules Instagram posts for businesses. It generates copy, designs images in brand colors, and provides a review workflow before publishing. Users can connect their Instagram professional accounts, choose automatic or manual modes, and also request blog articles. The service offers a free starter plan with limited credits and paid plans for higher volume, handling content creation, scheduling, and analytics.
image: https://smartgenius.app/og/home.png
json_schemas:
- name: GetOauthDeviceAuthorizationResponse
  property_count: 4
  slug: smartgenius-app-get-oauth-device-authorization-response
- name: GetV1UsageResponse
  property_count: 4
  slug: smartgenius-app-get-v1-usage-response
- name: PostV1ImagesRequest
  property_count: 4
  slug: smartgenius-app-post-v1-images-request
- name: PostV1ProfilesProfileArticlesRequest
  property_count: 8
  slug: smartgenius-app-post-v1-profiles-profile-articles-request
- name: PostV1ProfilesProfilePostsRequest
  property_count: 9
  slug: smartgenius-app-post-v1-profiles-profile-posts-request
- name: PostV1ProfilesRequest
  property_count: 5
  slug: smartgenius-app-post-v1-profiles-request
jsonld:
- class_count: 11
  name: Smartgenius App Context
  property_count: 36
  slug: smartgenius-app-context
layout: provider
modified: '2026-11-24'
name: SmartGenius
nav: Providers
network: true
overview: 'SmartGenius is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Automation, Marketing, Instagram, and Software-as-a-Service.


  The SmartGenius catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SmartGenius'' developer surface includes engineering blog, documentation, support, and 13 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SmartGenius API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: smartgenius-app-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmartGenius Domain Security
  slug: smartgenius-app-domain-security
  summary_line: TLSv1.3
slug: smartgenius-app
tags:
- Social Media
- Automation
- Marketing
- Instagram
- Software-as-a-Service
website: https://smartgenius.app/
---
