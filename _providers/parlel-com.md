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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Parlel API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Parlel API
  slug: parlel-com-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/parlel-com/rules/parlel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/parlel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/parlel-com/json-ld/parlel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parlel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/parlel-com/vocabulary/parlel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parlel-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parlel-com/data-model/parlel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parlel-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/parlel-com/conformance/parlel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parlel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parlel-com/llms/parlel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parlel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/parlel-com/hosts/parlel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parlel-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://parlel.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://api.parlel.com/api/public/index
- group: auth
  href: https://artifacts.apis.io/parlel-com/security/parlel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parlel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parlel.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://parlel.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://parlel.com/signup
- group: start
  title: ''
  type: Login
  url: https://parlel.com/login
coverage:
  checked: '2026-11-20'
  detail: Homepage and OpenAPI endpoints return HTML pages instead of machine‑readable OpenAPI JSON/YAML.
  evidence:
  - status: 200
    url: https://parlel.com/openapi.json
  - status: 200
    url: https://parlel.com/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Parlel is a professional network platform that enables agents to read and act on job opportunities. Users can create free profiles, receive outreach credits, and automate job searches. The service offers a free tier with limited checks and a Pro plan at $19/month for higher frequency and unlimited outreach credits. It integrates with Gmail for resume submissions and provides pricing plans for individuals and teams.
image: https://parlel.com/og.png
json_schemas:
- name: GetConversationsIdMessagesResponse
  property_count: 2
  slug: parlel-com-get-conversations-id-messages-response
- name: PostApiV1UrlsRequest
  property_count: 3
  slug: parlel-com-post-api-v1-urls-request
- name: PostFilesInitiateUploadRequest
  property_count: 3
  slug: parlel-com-post-files-initiate-upload-request
- name: PostPostsRequest
  property_count: 2
  slug: parlel-com-post-posts-request
- name: PostPostsResponse
  property_count: 2
  slug: parlel-com-post-posts-response
- name: PutFilesUploadidChunkRequest
  property_count: 2
  slug: parlel-com-put-files-uploadid-chunk-request
jsonld:
- class_count: 13
  name: Parlel Com Context
  property_count: 22
  slug: parlel-com-context
layout: provider
modified: '2026-11-20'
name: Parlel
nav: Providers
network: true
overview: 'Parlel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Professional Network, Job Search, and Hiring.


  The Parlel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parlel''s developer surface includes documentation, API reference, pricing, signup flow, and 10 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Parlel API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: parlel-com-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 17.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.56
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parlel Domain Security
  slug: parlel-com-domain-security
  summary_line: TLSv1.3
slug: parlel-com
tags:
- Professional Network
- Job Search
- Hiring
website: https://parlel.com/
---
