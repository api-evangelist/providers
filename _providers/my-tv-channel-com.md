---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: My TV Channel Agentic Access
  operation_count: 23
  slug: my-tv-channel-com-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://my-tv-channel.com/api/mytvchannel
  baseurl_source: declared
  description: Who am I, what may I do, and how much of it is left.
  name: My TV Channel Account API
  slug: my-tv-channel-com-account-api
- baseURL: https://my-tv-channel.com/api/mytvchannel
  baseurl_source: declared
  description: Create, inspect, update and archive channels.
  name: My TV Channel Channels API
  slug: my-tv-channel-com-channels-api
- baseURL: https://my-tv-channel.com/api/mytvchannel
  baseurl_source: declared
  description: Get video in, and follow it through transcoding to ready.
  name: My TV Channel Content API
  slug: my-tv-channel-com-content-api
- baseURL: https://my-tv-channel.com/api/mytvchannel
  baseurl_source: declared
  description: Shape what actually airs, and when.
  name: My TV Channel Scheduling API
  slug: my-tv-channel-com-scheduling-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/my-tv-channel-com/capabilities/my-tv-channel-com-capability-edges.yml
  title: My TV Channel Business Capability Map
  type: CapabilityMap
  url: capabilities/my-tv-channel-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/my-tv-channel-com/agentic-access/my-tv-channel-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/my-tv-channel-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/my-tv-channel-com/rules/my-tv-channel-com-rules.yml
  title: ''
  type: Spectral
  url: rules/my-tv-channel-com-rules.yml
- group: design
  href: https://artifacts.apis.io/my-tv-channel-com/json-ld/my-tv-channel-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/my-tv-channel-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/my-tv-channel-com/vocabulary/my-tv-channel-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/my-tv-channel-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/my-tv-channel-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/my-tv-channel-com/data-model/my-tv-channel-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/my-tv-channel-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/my-tv-channel-com/authentication/my-tv-channel-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/my-tv-channel-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/my-tv-channel-com/lifecycle/my-tv-channel-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/my-tv-channel-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/my-tv-channel-com/errors/my-tv-channel-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/my-tv-channel-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/my-tv-channel-com/conformance/my-tv-channel-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/my-tv-channel-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/my-tv-channel-com/llms/my-tv-channel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/my-tv-channel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/my-tv-channel-com/mcp/my-tv-channel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/my-tv-channel-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/my-tv-channel-com/hosts/my-tv-channel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/my-tv-channel-com-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://my-tv-channel.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/my-tv-channel-com/security/my-tv-channel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/my-tv-channel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://my-tv-channel.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://my-tv-channel.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://my-tv-channel.com/terms.html
- group: company
  title: ''
  type: Blog
  url: https://my-tv-channel.com/blog/
created: '2026-11-18'
description: My TV Channel enables users to create, manage, and broadcast their own 24/7 linear TV channel. It provides tools for video upload, transcoding, smart scheduling, adaptive bitrate streaming, and multi‑platform distribution (iOS, Android, web, Roku, Fire TV). Users can monetize via pay‑per‑view or subscriptions, and the service includes analytics, chat, and interactive quizzes. The platform targets creators, brands, and communities seeking a custom broadcast channel without building infrastructure.
image: https://my-tv-channel.com/og-image.png?v=20261112b
json_schemas:
- name: AccountStatus
  property_count: 8
  slug: my-tv-channel-com-account-status
- name: Asset
  property_count: 8
  slug: my-tv-channel-com-asset
- name: Channel
  property_count: 12
  slug: my-tv-channel-com-channel
- name: CreateChannelRequest
  property_count: 10
  slug: my-tv-channel-com-create-channel-request
- name: RuleSet
  property_count: 3
  slug: my-tv-channel-com-rule-set
- name: ScheduleEntry
  property_count: 9
  slug: my-tv-channel-com-schedule-entry
jsonld:
- class_count: 10
  name: My Tv Channel Com Context
  property_count: 52
  slug: my-tv-channel-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at my-tv-channel.com requiring an API key.
  name: My TV Channel MCP Server
  slug: my-tv-channel-com-mcp-yml
modified: '2026-11-18'
name: My TV Channel
nav: Providers
network: true
overview: 'My TV Channel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Channels API, Content API, and 1 more. Tagged areas include Media, Streaming, Video, Platform, and Creators.


  The My TV Channel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  My TV Channel''s developer surface includes authentication, API reference, engineering blog, and 17 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: My TV Channel API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 5
  slug: my-tv-channel-com-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: My TV Channel Authentication
  slug: my-tv-channel-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: My TV Channel Domain Security
  slug: my-tv-channel-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: my-tv-channel-com-create-channel
  slug: my-tv-channel-com-create-channel
  url: https://artifacts.apis.io/my-tv-channel-com/skills/my-tv-channel-com-create-channel.md
- name: my-tv-channel-com-regenerate-and-fetch-schedule
  slug: my-tv-channel-com-regenerate-and-fetch-schedule
  url: https://artifacts.apis.io/my-tv-channel-com/skills/my-tv-channel-com-regenerate-and-fetch-schedule.md
- name: my-tv-channel-com-upload-and-publish
  slug: my-tv-channel-com-upload-and-publish
  url: https://artifacts.apis.io/my-tv-channel-com/skills/my-tv-channel-com-upload-and-publish.md
slug: my-tv-channel-com
tags:
- Media
- Streaming
- Video
- Platform
- Creators
website: https://my-tv-channel.com/
---
