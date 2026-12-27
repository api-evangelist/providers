---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: platform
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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API providing access to Memoket data and operations.
  name: Memoket GraphQL API
  slug: memoket-graphql-api
- baseURL: https://api.memoket.ai
  baseurl_source: declared
  description: 'Memoket API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Memoket API
  slug: memoket-ai-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/memoket-ai/capabilities/memoket-ai-capability-edges.yml
  title: Memoket Business Capability Map
  type: CapabilityMap
  url: capabilities/memoket-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/memoket-ai/plans/memoket-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memoket-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/memoket-ai/rules/memoket-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/memoket-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/memoket-ai/json-ld/memoket-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memoket-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/memoket-ai/vocabulary/memoket-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memoket-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/memoket-ai/data-model/memoket-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memoket-ai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.memoket.ai/
- group: design
  href: https://artifacts.apis.io/memoket-ai/conformance/memoket-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memoket-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memoket-ai/llms/memoket-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memoket-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/memoket-ai/mcp/memoket-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/memoket-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/memoket-ai/well-known/memoket-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memoket-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/memoket-ai/hosts/memoket-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memoket-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/memoket-ai/vendors/memoket-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memoket-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memoket.ai/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memoket.ai/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://memoket.ai/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/memoket
- group: start
  title: ''
  type: GettingStarted
  url: https://memoket.ai/pages/quick-start
- group: auth
  href: https://artifacts.apis.io/memoket-ai/security/memoket-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/memoket-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/memoket-ai/security/memoket-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memoket-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memoket.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/memoket/memoket-kite
created: '2026-11-18'
description: Memoket creates a lightweight AI wristband that records conversations and uses on‑device intelligence to generate summaries, actionable items, and contextual links to the tools you use. The wearable personal AI agent helps users capture, organize, and act on spoken information, offering seamless integration with productivity workflows and a focus on privacy and convenience.
image: https://memoket.ai/cdn/shop/t/251/assets/hero-3.png?v=172425249136574514661794912456
json_schemas:
- name: GetResponse
  property_count: 6
  slug: memoket-ai-get-response
- name: PostV1ToolsDownloadAudioResponse
  property_count: 5
  slug: memoket-ai-post-v1-tools-download-audio-response
- name: PostV1ToolsGetBriefResponse
  property_count: 6
  slug: memoket-ai-post-v1-tools-get-brief-response
- name: PostV1ToolsGetConversationsResponse
  property_count: 6
  slug: memoket-ai-post-v1-tools-get-conversations-response
- name: PostV1ToolsGetSummariesResponse
  property_count: 6
  slug: memoket-ai-post-v1-tools-get-summaries-response
- name: PostV1ToolsGetTranscriptsByParticipantResponse
  property_count: 4
  slug: memoket-ai-post-v1-tools-get-transcripts-by-participant-response
jsonld:
- class_count: 16
  name: Memoket Ai Context
  property_count: 21
  slug: memoket-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.memoket.ai.
  name: Memoket MCP Server
  slug: memoket-ai-mcp-yml
modified: '2026-11-18'
name: Memoket
nav: Providers
network: true
overview: 'Memoket is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Wearables, Productivity, and Privacy.


  The Memoket catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Memoket''s developer surface includes getting-started guide and 21 more developer resources.'
plans:
- name: Memoket Plans Pricing
  plan_count: 1
  slug: memoket-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Memoket API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: memoket-ai-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 31.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 17.9
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memoket-ai/memoket-ai-2026-12-08T230720.png
security:
- kind: domain-security
  name: Memoket Domain Security
  slug: memoket-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Memoket Trust Center
  slug: memoket-ai-trust-center
  summary_line: SOC 2
slug: memoket-ai
tags:
- Company
- Artificial Intelligence
- Wearables
- Productivity
- Privacy
website: https://memoket.ai/
---
