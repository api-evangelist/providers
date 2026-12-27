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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Markaestro API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Markaestro API
  slug: markaestro-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/markaestro-com/capabilities/markaestro-com-capability-edges.yml
  title: Markaestro Business Capability Map
  type: CapabilityMap
  url: capabilities/markaestro-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/markaestro-com/plans/markaestro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markaestro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/markaestro-com/rules/markaestro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/markaestro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/markaestro-com/json-ld/markaestro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/markaestro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/markaestro-com/vocabulary/markaestro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/markaestro-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/markaestro-com/data-model/markaestro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/markaestro-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/markaestro-com/conformance/markaestro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/markaestro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/markaestro-com/llms/markaestro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markaestro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/markaestro-com/well-known/markaestro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/markaestro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/markaestro-com/hosts/markaestro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/markaestro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/markaestro-com/vendors/markaestro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/markaestro-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://markaestro.com/login
- group: other
  title: ''
  type: Leadership
  url: https://markaestro.com/features/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://markaestro.com/changelog
- group: auth
  href: https://artifacts.apis.io/markaestro-com/security/markaestro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markaestro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markaestro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://markaestro.com/developers/agents
- group: docs
  title: ''
  type: Documentation
  url: https://markaestro.com/developers/api
- group: docs
  title: ''
  type: APIReference
  url: https://markaestro.com/developers/api
- group: operate
  title: ''
  type: Support
  url: https://markaestro.com/contact
- group: company
  title: ''
  type: Blog
  url: https://markaestro.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://markaestro.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markaestro.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markaestro.com/privacy
created: '2026-11-17'
description: Markaestro provides a social media scheduling platform that lets users manage multiple brands from a single calendar and publish to eight channels, including Instagram, TikTok, Threads, LinkedIn, Facebook, Pinterest, X, and YouTube. It targets founders, small businesses, agencies, freelancers, and creators who need brand isolation, client approval workflows, and automated evergreen recycling. The service includes a public REST API and AI‑agent integration for scripted posting.
image: https://markaestro.com/og.png
json_schemas:
- name: PostApiConnectV1MediaCreateUploadUrlRequest
  property_count: 3
  slug: markaestro-com-post-api-connect-v1-media-create-upload-url-request
- name: PostApiConnectV1PostsRequest
  property_count: 5
  slug: markaestro-com-post-api-connect-v1-posts-request
- name: PostApiPublicV1MediaUploadSessionsRequest
  property_count: 3
  slug: markaestro-com-post-api-public-v1-media-upload-sessions-request
- name: PostApiPublicV1OauthTokenRequest
  property_count: 4
  slug: markaestro-com-post-api-public-v1-oauth-token-request
- name: PostApiPublicV1OauthTokenResponse
  property_count: 5
  slug: markaestro-com-post-api-public-v1-oauth-token-response
- name: PostApiPublicV1PostsRequest
  property_count: 6
  slug: markaestro-com-post-api-public-v1-posts-request
jsonld:
- class_count: 15
  name: Markaestro Com Context
  property_count: 37
  slug: markaestro-com-context
layout: provider
modified: '2026-11-17'
name: Markaestro
nav: Providers
network: true
overview: 'Markaestro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Scheduling, AI Agents, Evergreen Recycling, Client Approval, and Calendar.


  The Markaestro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Markaestro''s developer surface includes changelog, documentation, API reference, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Markaestro Plans Pricing
  plan_count: 4
  slug: markaestro-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Markaestro API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: markaestro-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 33.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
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
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/markaestro-com/markaestro-com-2026-12-08T230124.png
security:
- kind: domain-security
  name: Markaestro Domain Security
  slug: markaestro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: markaestro-com
tags:
- Social Media Scheduling
- AI Agents
- Evergreen Recycling
- Client Approval
- Calendar
website: https://markaestro.com/
---
