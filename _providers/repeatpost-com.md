---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for RepeatPost, documented at the Help Center.
  name: RepeatPost API
  slug: repeatpost-api
- description: 'RepeatPost API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: RepeatPost API
  slug: repeatpost-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/repeatpost-com/plans/repeatpost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repeatpost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/repeatpost-com/rules/repeatpost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/repeatpost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/repeatpost-com/json-ld/repeatpost-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/repeatpost-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/repeatpost-com/vocabulary/repeatpost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/repeatpost-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/repeatpost-com/data-model/repeatpost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repeatpost-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/repeatpost-com/conformance/repeatpost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repeatpost-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/repeatpost-com/llms/repeatpost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repeatpost-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/repeatpost-com/well-known/repeatpost-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/repeatpost-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/repeatpost-com/well-known/repeatpost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repeatpost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/repeatpost-com/hosts/repeatpost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/repeatpost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/repeatpost-com/vendors/repeatpost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/repeatpost-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.repeatpost.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.repeatpost.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.repeatpost.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.repeatpost.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.repeatpost.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.repeatpost.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.repeatpost.com/getting-started/create-account
- group: docs
  title: ''
  type: Documentation
  url: https://help.repeatpost.com/
- group: auth
  href: https://artifacts.apis.io/repeatpost-com/security/repeatpost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repeatpost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repeatpost.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://help.repeatpost.com/mcp
  - status: 401
    url: https://api.repeatpost.com/mcp
  - status: 401
    url: https://status.repeatpost.com/api/graphql
  - status: 401
    url: https://status.repeatpost.com/api/mcp
  - status: 200
    url: https://repeatpost.com/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: RepeatPost provides an AI‑first platform that lets creators, agencies, small businesses, marketing teams and enterprises create, schedule and publish social media posts to 16+ channels. It offers AI‑generated captions, hashtags and images, a unified social inbox, analytics dashboards and team collaboration tools such as workspaces, role management and approval workflows.
image: https://www.repeatpost.com/images/og/repeatpost-og-1200x630.png
json_schemas:
- name: GetPageIdFeedResponse
  property_count: 4
  slug: repeatpost-com-get-page-id-feed-response
- name: GetV270PageIdStoriesResponse
  property_count: 7
  slug: repeatpost-com-get-v270-page-id-stories-response
- name: Get2TweetsResponse
  property_count: 2
  slug: repeatpost-com-get2-tweets-response
- name: PostIgApiUploadRequest
  property_count: 4
  slug: repeatpost-com-post-ig-api-upload-request
- name: PostIgApiUploadResponse
  property_count: 3
  slug: repeatpost-com-post-ig-api-upload-response
- name: PostUserIdResponse
  property_count: 4
  slug: repeatpost-com-post-user-id-response
jsonld:
- class_count: 22
  name: Repeatpost Com Context
  property_count: 36
  slug: repeatpost-com-context
layout: provider
modified: '2026-11-23'
name: RepeatPost
nav: Providers
network: true
overview: 'RepeatPost is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Marketing, Automation, and Content Creation.


  The RepeatPost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RepeatPost''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: RepeatPost Plans Pricing
  plan_count: 3
  slug: repeatpost-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: RepeatPost API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: repeatpost-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 35.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RepeatPost Domain Security
  slug: repeatpost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: repeatpost-com
tags:
- Artificial Intelligence
- Social Media
- Marketing
- Automation
- Content Creation
website: https://repeatpost.com/
---
