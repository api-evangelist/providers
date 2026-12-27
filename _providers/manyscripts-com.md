---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for ManyScripts transcription service, documented at https://www.manyscripts.com/docs
  name: ManyScripts API
  slug: manyscripts-api
- description: 'ManyScripts API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: ManyScripts API
  slug: manyscripts-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/manyscripts-com/capabilities/manyscripts-com-capability-edges.yml
  title: ManyScripts Business Capability Map
  type: CapabilityMap
  url: capabilities/manyscripts-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/manyscripts-com/rate-limits/manyscripts-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/manyscripts-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/manyscripts-com/plans/manyscripts-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manyscripts-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/manyscripts-com/rules/manyscripts-com-rules.yml
  title: ''
  type: Spectral
  url: rules/manyscripts-com-rules.yml
- group: design
  href: https://artifacts.apis.io/manyscripts-com/json-ld/manyscripts-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/manyscripts-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/manyscripts-com/vocabulary/manyscripts-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/manyscripts-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/manyscripts-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/manyscripts-com/data-model/manyscripts-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/manyscripts-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/manyscripts-com/changelog/manyscripts-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/manyscripts-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/manyscripts-com/authentication/manyscripts-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manyscripts-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/manyscripts-com/conformance/manyscripts-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manyscripts-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/manyscripts-com/llms/manyscripts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manyscripts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/manyscripts-com/mcp/manyscripts-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/manyscripts-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/manyscripts-com/well-known/manyscripts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manyscripts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/manyscripts-com/hosts/manyscripts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manyscripts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/manyscripts-com/vendors/manyscripts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manyscripts-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.manyscripts.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.manyscripts.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manyscripts.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.manyscripts.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.manyscripts.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.manyscripts.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.manyscripts.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.manyscripts.com/docs/api-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.manyscripts.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/manyscripts-com/security/manyscripts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manyscripts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manyscripts.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://www.manyscripts.com/api/mcp
  - status: 401
    url: https://manyscripts.com/api/mcp
  - status: 200
    url: https://manyscripts.com/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: ManyScripts is a web application that transcribes spoken audio from short-form videos into plain text. Launched in July 2026, it helps creators, marketers, and media buyers extract and analyze video transcripts across platforms like TikTok, YouTube, Instagram, Facebook, X, Xiaohongshu, Bluesky, and LinkedIn. Users paste a video link and receive a full transcript without needing an editor or desktop app.
image: https://www.manyscripts.com/opengraph-2026-10-13b.jpg
json_schemas:
- name: GetApiV1MeResponse
  property_count: 1
  slug: manyscripts-com-get-api-v1-me-response
- name: GetApiV1TranscriptJobidResponse
  property_count: 3
  slug: manyscripts-com-get-api-v1-transcript-jobid-response
- name: PostApiV1MeRequest
  property_count: 1
  slug: manyscripts-com-post-api-v1-me-request
- name: PostApiV1TranscriptRequest
  property_count: 1
  slug: manyscripts-com-post-api-v1-transcript-request
jsonld:
- class_count: 4
  name: Manyscripts Com Context
  property_count: 5
  slug: manyscripts-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.manyscripts.com requiring OAuth.
  name: ManyScripts MCP Server
  slug: manyscripts-com-mcp-yml
modified: '2026-11-17'
name: ManyScripts
nav: Providers
network: true
overview: 'ManyScripts is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Transcription, Video, Artificial Intelligence, Creator Tools, and Marketing.


  The ManyScripts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ManyScripts'' developer surface includes changelog, authentication, support, pricing, documentation, engineering blog, getting-started guide, and 20 more developer resources.'
plans:
- name: ManyScripts Plans Pricing
  plan_count: 3
  slug: manyscripts-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: ManyScripts Rate Limits
  slug: manyscripts-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ManyScripts API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: manyscripts-com-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 40.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.8
    catalog_earned_first_party: 20.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 52.8
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manyscripts-com/manyscripts-com-2026-12-08T230009.png
security:
- kind: authentication
  name: ManyScripts Authentication
  slug: manyscripts-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ManyScripts Domain Security
  slug: manyscripts-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manyscripts-com
tags:
- Transcription
- Video
- Artificial Intelligence
- Creator Tools
- Marketing
website: https://manyscripts.com/
---
