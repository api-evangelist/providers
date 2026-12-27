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
  band: agent-aware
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to upload videos, analyze clips, edit boards, and render highlight reels. Authenticated via API key.
  name: AIClipMaker API
  slug: aiclipmaker-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/aiclipmaker-net/plans/aiclipmaker-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiclipmaker-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aiclipmaker-net/llms/aiclipmaker-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiclipmaker-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiclipmaker-net/well-known/aiclipmaker-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiclipmaker-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiclipmaker-net/hosts/aiclipmaker-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiclipmaker-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiclipmaker-net/vendors/aiclipmaker-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiclipmaker-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiclipmaker.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aiclipmaker.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiclipmaker.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aiclipmaker.net/pricing
- group: auth
  href: https://artifacts.apis.io/aiclipmaker-net/security/aiclipmaker-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiclipmaker-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiclipmaker.net
- group: docs
  title: ''
  type: Documentation
  url: https://aiclipmaker.net/docs
coverage:
  checked: '2026-12-07'
  detail: The provider's API reference page is HTML without a published OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://aiclipmaker.net/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: AIClipMaker.net provides an online service that lets users upload long video footage and automatically generates short highlight reels. The platform uses AI to score candidate clips, offers a free editing board where users can tweak selections, and then renders the final video in common formats such as MP4 (16:9 or 9:16). It supports up to ten video inputs per project, offers credit‑based pricing, and includes a REST API for programmatic clip generation and management.
image: https://aiclipmaker.net/og.jpg
json_schemas:
- name: GetApiReelsProjectsResponse
  property_count: 6
  slug: aiclipmaker-net-get-api-reels-projects-response
- name: PostApiReelsBatchRequest
  property_count: 10
  slug: aiclipmaker-net-post-api-reels-batch-request
- name: PostApiReelsBatchResponse
  property_count: 2
  slug: aiclipmaker-net-post-api-reels-batch-response
- name: PostApiReelsProjectsRequest
  property_count: 3
  slug: aiclipmaker-net-post-api-reels-projects-request
- name: PostApiReelsProjectsResponse
  property_count: 3
  slug: aiclipmaker-net-post-api-reels-projects-response
- name: PostApiReelsRendersRequest
  property_count: 3
  slug: aiclipmaker-net-post-api-reels-renders-request
jsonld:
- class_count: 21
  name: Aiclipmaker Net Context
  property_count: 41
  slug: aiclipmaker-net-context
layout: provider
modified: '2026-12-07'
name: AIClipMaker.net
nav: Providers
network: true
overview: 'AIClipMaker.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Editing, and Highlight.


  The AIClipMaker.net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AIClipMaker.net''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: AIClipMaker.net Plans Pricing
  plan_count: 6
  slug: aiclipmaker-net-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: AIClipMaker.net API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: aiclipmaker-net-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 26.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 19.4
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiclipmaker-net/aiclipmaker-net-2026-12-08T092104.png
security:
- kind: domain-security
  name: AIClipMaker.net Domain Security
  slug: aiclipmaker-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiclipmaker-net
tags:
- Company
- Artificial Intelligence
- Video
- Editing
- Highlight
website: https://aiclipmaker.net
---
