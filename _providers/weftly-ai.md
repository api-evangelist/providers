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
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Woven Record Media, Inc. Agentic Access
  operation_count: 12
  slug: weftly-ai-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.weftly.ai
  baseurl_source: declared
  description: The Jobs API from Woven Record Media, Inc. — 9 operation(s) for jobs.
  name: Woven Record Media, Inc. Jobs API
  slug: weftly-ai-jobs-api
- baseURL: https://api.weftly.ai
  baseurl_source: declared
  description: The Sessions API from Woven Record Media, Inc. — 2 operation(s) for sessions.
  name: Woven Record Media, Inc. Sessions API
  slug: weftly-ai-sessions-api
- baseURL: https://api.weftly.ai
  baseurl_source: declared
  description: The Test API from Woven Record Media, Inc. — 1 operation(s) for test.
  name: Woven Record Media, Inc. Test API
  slug: weftly-ai-test-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/weftly-ai/agentic-access/weftly-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weftly-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/weftly-ai/rules/weftly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/weftly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/weftly-ai/json-ld/weftly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weftly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/weftly-ai/vocabulary/weftly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weftly-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/weftly-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/weftly-ai/data-model/weftly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weftly-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/weftly-ai/errors/weftly-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weftly-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weftly-ai/conformance/weftly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weftly-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weftly-ai/llms/weftly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weftly-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/weftly-ai/a2a/weftly-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/weftly-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/weftly-ai/mcp/weftly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weftly-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/weftly-ai/well-known/weftly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weftly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/weftly-ai/hosts/weftly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weftly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/weftly-ai/vendors/weftly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weftly-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weftly.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weftly.ai/legal/privacy/
- group: company
  title: ''
  type: Blog
  url: https://weftly.ai/blog/
- group: auth
  href: https://artifacts.apis.io/weftly-ai/authentication/weftly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weftly-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/weftly-ai/security/weftly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weftly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weftly.ai/
created: '2026-11-28'
description: Weftly, operated by Woven Record Media, Inc., provides an AI‑powered MCP server that lets creators transcribe, summarize, and clip video content on demand. Users can upload audio or video files and receive timestamped transcripts, concise summaries, or short highlight clips, paying per job via card or crypto. The service runs without accounts or subscriptions, automatically deletes files after 24–72 hours, and integrates with Claude, Discord, and other agents.
image: https://weftly.ai/og-image.png
json_schemas:
- name: CreateJobRequest
  property_count: 23
  slug: weftly-ai-create-job-request
- name: CreateJobResponse
  property_count: 9
  slug: weftly-ai-create-job-response
- name: CreateSessionResponse
  property_count: 3
  slug: weftly-ai-create-session-response
- name: Job
  property_count: 17
  slug: weftly-ai-job
- name: Session
  property_count: 7
  slug: weftly-ai-session
- name: UploadUrlResponse
  property_count: 2
  slug: weftly-ai-upload-url-response
jsonld:
- class_count: 15
  name: Weftly Ai Context
  property_count: 64
  slug: weftly-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.weftly.ai.
  name: Woven Record Media, Inc. MCP Server
  slug: weftly-ai-mcp-yml
modified: '2026-11-28'
name: Woven Record Media, Inc.
nav: Providers
network: true
overview: 'Woven Record Media, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Jobs API, Sessions API, and Test API. Tagged areas include Video, Transcription, Artificial Intelligence, Content Creation, and MCP.


  The Woven Record Media, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Woven Record Media, Inc.''s developer surface includes engineering blog, authentication, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Woven Record Media, Inc. API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: weftly-ai-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.19
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 15.7
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Woven Record Media, Inc. Authentication
  slug: weftly-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Woven Record Media, Inc. Domain Security
  slug: weftly-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 2
skills:
- name: weftly-ai-create-and-download-job
  slug: weftly-ai-create-and-download-job
  url: https://artifacts.apis.io/weftly-ai/skills/weftly-ai-create-and-download-job.md
- name: weftly-ai-create-and-get-session
  slug: weftly-ai-create-and-get-session
  url: https://artifacts.apis.io/weftly-ai/skills/weftly-ai-create-and-get-session.md
slug: weftly-ai
tags:
- Video
- Transcription
- Artificial Intelligence
- Content Creation
- MCP
website: https://weftly.ai/
---
