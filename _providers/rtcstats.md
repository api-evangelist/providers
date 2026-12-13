---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: true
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
    idempotency: documented
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: rtcStats Agentic Access
  operation_count: 14
  slug: rtcstats-agentic-access
  summary_line: 14 operations · 7 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.rtcstats.com/v1.0
  baseurl_source: declared
  description: REST API for uploading webrtc-internals and rtcstats dumps, running analysis, and reading analyzed sessions, observations, Experience Scores, tags, filters and account quota.
  name: rtcStats API
  phrasing_intents:
  - id: upload
    intent: Upload a WebRTC dump file
    question: How do I upload a WebRTC internal dump file to my account in chunks?
  - id: analyze
    intent: Analyze a WebRTC dump and return scores
    question: How do I get experience, audio and video scores from a WebRTC dump?
  - id: enrich
    intent: Process a WebRTC stats file
    question: Can I get only the observed scores from a WebRTC stats file?
  - id: mcpStreamablePost
    intent: Connect an MCP client to the streamable endpoint
    question: How do I connect an MCP client to the streamable HTTP transport?
  - id: quota
    intent: Check my account's credit quota
    question: How many credits do I have left on my account?
  - id: observations
    intent: List the analyzer's observation types
    question: What observation types can the analyzer emit?
  - id: listSessions
    intent: List stored WebRTC sessions
    question: Which WebRTC sessions have I stored in my account?
  - id: session
    intent: Get a stored WebRTC session's summary and scores
    question: How do I see the summary and scores for one stored WebRTC session?
  phrasing_ops: 10
  slug: rtcstats-rtcstats-api-api
- description: Hosted Model Context Protocol server over Streamable HTTP, so coding agents can query analyzed WebRTC sessions. Tools get_quota, list_sessions, get_session, get_observation_explanation and list_filter
  name: rtcStats MCP Server
  slug: rtcstats-mcp-server
artifact_total: 27
collections:
- collection_type: open
  name: rtcStats rtcStats API API
  slug: open-rtcstats-rtcstats-api-api
common:
- group: design
  href: https://artifacts.apis.io/rtcstats/conventions/rtcstats-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rtcstats-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/rtcstats/finops/rtcstats-finops.yml
  title: ''
  type: FinOps
  url: finops/rtcstats-finops.yml
- group: build
  href: https://artifacts.apis.io/rtcstats/integrations/rtcstats-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/rtcstats-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rtcstats/capabilities/rtcstats-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/rtcstats-capability-edges.yml
- group: agent
  title: ''
  type: AgenticAccess
  url: https://rtcstats.com/schemas/agentic-access.yml
- group: agent
  title: ''
  type: AgentSkill
  url: https://rtcstats.com/.well-known/agent-skills/rtcstats/SKILL.md
- group: commercial
  href: https://artifacts.apis.io/rtcstats/plans/rtcstats-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rtcstats-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rtcstats/json-ld/rtcstats-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rtcstats-context.jsonld
- group: design
  href: https://artifacts.apis.io/rtcstats/vocabulary/rtcstats-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rtcstats-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/rtcstats/sandbox/rtcstats-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rtcstats-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://rtcstats.com/trust
- group: auth
  title: ''
  type: Security
  url: https://rtcstats.com/trust
- group: operate
  href: https://artifacts.apis.io/rtcstats/lifecycle/rtcstats-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rtcstats-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/rtcstats/a2a/rtcstats-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rtcstats-a2a.yml
- group: other
  href: https://artifacts.apis.io/rtcstats/hosts/rtcstats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rtcstats-hosts.yml
- group: other
  href: https://artifacts.apis.io/rtcstats/vendors/rtcstats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rtcstats-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rtcstats/security/rtcstats-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rtcstats-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rtcstats/security/rtcstats-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rtcstats-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.rtcstats.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/rtcstats/rtcstats/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/rtcstats/rtcstats/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/rtcstats/rtcstats/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/rtcstats/agentic-access/rtcstats-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rtcstats-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rtcstats/security/rtcstats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rtcstats-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rtcstats/authentication/rtcstats-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rtcstats-authentication.yml
- group: build
  href: https://artifacts.apis.io/rtcstats/packages/rtcstats-packages.yml
  title: ''
  type: Packages
  url: packages/rtcstats-packages.yml
- group: build
  href: https://artifacts.apis.io/rtcstats/packages/rtcstats-packages.yml
  title: ''
  type: SDKs
  url: packages/rtcstats-packages.yml
- group: agent
  href: https://artifacts.apis.io/rtcstats/mcp/rtcstats-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rtcstats-mcp.yml
- group: build
  href: https://artifacts.apis.io/rtcstats/mcp/rtcstats-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rtcstats-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rtcstats/llms/rtcstats-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rtcstats-llms.txt
- group: other
  href: https://artifacts.apis.io/rtcstats/overlays/rtcstats-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rtcstats-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/rtcstats/conformance/rtcstats-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rtcstats-conformance.yml
- group: design
  href: https://artifacts.apis.io/rtcstats/errors/rtcstats-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rtcstats-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rtcstats/lifecycle/rtcstats-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rtcstats-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rtcstats/conventions/rtcstats-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rtcstats-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rtcstats/changelog/rtcstats-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rtcstats-changelog.yml
- group: design
  href: https://artifacts.apis.io/rtcstats/components/rtcstats-components.yml
  title: ''
  type: Components
  url: components/rtcstats-components.yml
- group: design
  href: https://artifacts.apis.io/rtcstats/data-model/rtcstats-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rtcstats-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rtcstats/rate-limits/rtcstats-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rtcstats-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rtcstats/plans/rtcstats-plans.yml
  title: ''
  type: Plans
  url: plans/rtcstats-plans.yml
- group: agent
  href: https://artifacts.apis.io/rtcstats/skills/_index.json
  title: ''
  type: AgentSkill
  url: skills/_index.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rtcstats.com/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://rtcstats.com/kb
- group: docs
  title: ''
  type: APIReference
  url: https://rtcstats.com/api-docs.md
- group: start
  title: ''
  type: GettingStarted
  url: https://rtcstats.com/kb/getting-started
- group: operate
  title: ''
  type: Support
  url: https://rtcstats.com/support
- group: company
  title: ''
  type: Blog
  url: https://rtcstats.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://rtcstats.com/blog/category/release
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rtcstats
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/rtcstats/rtcstats
- group: commercial
  title: ''
  type: Pricing
  url: https://rtcstats.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://rtcstats.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rtcstats.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rtcstats.com/privacy
- group: other
  title: ''
  type: APIsJSON
  url: https://rtcstats.com/apis.yml
- group: agent
  href: https://artifacts.apis.io/rtcstats/well-known/rtcstats-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rtcstats-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://rtcstats.com/.well-known/api-catalog
- group: other
  title: ''
  type: APICatalog
  url: https://api.rtcstats.com/.well-known/api-catalog
- group: other
  title: ''
  type: AgentCard
  url: https://rtcstats.com/.well-known/agent-card.json
- group: other
  title: ''
  type: AgentCard
  url: https://api.rtcstats.com/.well-known/agent-card.json
- group: auth
  title: ''
  type: SecurityTxt
  url: https://rtcstats.com/.well-known/security.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://api.rtcstats.com/.well-known/security.txt
- group: operate
  title: ''
  type: Deprecation
  url: https://rtcstats.com/deprecation
- group: operate
  title: ''
  type: ChangeLog
  url: https://rtcstats.com/changelog
- group: auth
  title: ''
  type: Compliance
  url: https://rtcstats.com/compliance
- group: other
  title: ''
  type: Subprocessors
  url: https://rtcstats.com/compliance
- group: commercial
  title: ''
  type: FinOps
  url: https://rtcstats.com/finops.json
- group: operate
  title: ''
  type: RateLimits
  url: https://rtcstats.com/api-docs#rate-limits
- group: build
  title: ''
  type: PostmanCollection
  url: https://rtcstats.com/schemas/rtcstats.postman_collection.json
- group: design
  title: ''
  type: SpectralRuleset
  url: https://rtcstats.com/schemas/spectral.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://rtcstats.com/schemas/vocabulary.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://rtcstats.com/schemas/index.json
- group: design
  title: ''
  type: JSONLD
  url: https://rtcstats.com/schemas/context.jsonld
- group: design
  title: ''
  type: Conformance
  url: https://rtcstats.com/schemas/conformance.yml
- group: other
  title: ''
  type: Overlay
  url: https://rtcstats.com/schemas/overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://rtcstats.com/kb/open-source
- group: commercial
  href: https://artifacts.apis.io/rtcstats/terms/rtcstats-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rtcstats-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rtcstats/privacy/rtcstats-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rtcstats-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/rtcstats/deprecation/rtcstats-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/rtcstats-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/rtcstats/eligibility/rtcstats-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rtcstats-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rtcstats/ai-preferences/rtcstats-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rtcstats-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rtcstats/data-license/rtcstats-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rtcstats-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://rtcstats.com/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://www.rtcstats.com/.well-known/agent-skills/index.json
created: '2026-08-09'
description: SaaS for developers to troubleshoot and monitor WebRTC applications. Users upload webrtc-internals/rtcstats dumps or stream stats to receive metrics, Observations, Deductions, an Experience Score, and an AI root-cause summary. Offers a REST API, a hosted MCP server, and an open-source collection SDK/collector.
finops:
- has_sources: true
  method: derived
  name: rtcStats Finops
  primary_unit: subscription
  service_category: ''
  slug: rtcstats-finops
  template: false
image: https://rtcstats.com/opengraph-image.png
json_schemas:
- name: AnalyzeResponseData
  property_count: 33
  slug: rtcstats-analyze-response-data
- name: EnrichResponse
  property_count: 3
  slug: rtcstats-enrich-response
- name: ObservationTypesResponse
  property_count: 2
  slug: rtcstats-observation-types-response
- name: QuotaResponse
  property_count: 4
  slug: rtcstats-quota-response
- name: SessionsListResponse
  property_count: 2
  slug: rtcstats-sessions-list-response
jsonld:
- class_count: 13
  name: Rtcstats Context
  property_count: 83
  slug: rtcstats-context
layout: provider
mcp_servers:
- description: rtcStats operates a first-party hosted MCP server over Streamable HTTP at https://api.rtcstats.com/v1.0/mcp, also declared in the OpenAPI as the mcpStreamablePost operation. As of 2026-12-07 tools/lis
  name: rtcStats MCP Server
  slug: rtcstats
modified: '2026-12-07'
name: rtcStats
nav: Providers
network: true
overview: 'rtcStats publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include WebRTC, Observability, Monitoring, Debugging, and Real-Time Communication.


  The rtcStats catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  rtcStats'' developer surface includes sandbox, authentication, changelog, documentation, API reference, getting-started guide, support, and 77 more developer resources.'
plans:
- name: rtcStats Plans Pricing
  plan_count: 3
  slug: rtcstats-plans-pricing
- name: rtcStats Plans
  plan_count: 3
  slug: rtcstats-plans
- name: rtcStats Price Estimates
  plan_count: 0
  slug: rtcstats-price-estimates
random_paper: 20
rate_limits:
- limit_count: 3
  name: rtcStats Rate Limits
  slug: rtcstats-rate-limits
rules:
- authorship: provider
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: rtcStats — provider spectral rules
  rule_count: 37
  severity_counts:
    error: 23
    hint: 0
    info: 3
    warn: 11
  slug: rtcstats-provider-spectral
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: rtcStats API Rules
  rule_count: 63
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 5
  slug: rtcstats-rules
score:
  band: exemplar
  composite: 79.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: base
      contribution: -5.79
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 82.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 79.63
  coverage:
    artifact_dirs: 50
    catalog_earned: 114.0
    catalog_earned_first_party: 47.0
    catalog_gap: 1.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.8
  facets:
    access_clarity: 95.7
    contract_governance: 100.0
    contract_quality: 70.2
    developer_ergonomics: 81.4
    discoverability: 90.0
    operational_transparency: 69.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 72.8
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rtcstats/rtcstats-2026-08-17T081649.png
security:
- kind: authentication
  name: rtcStats Authentication
  slug: rtcstats-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: rtcStats Domain Security
  slug: rtcstats-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: rtcStats Vulnerability Disclosure
  slug: rtcstats-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: rtcStats Trust Center
  slug: rtcstats-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: rtcstats-analyze-a-webrtc-dump
  slug: rtcstats-analyze-a-webrtc-dump
- name: rtcstats-enrich-self-hosted-collector
  slug: rtcstats-enrich-self-hosted-collector
- name: rtcstats-query-sessions-over-mcp
  slug: rtcstats-query-sessions-over-mcp
- name: rtcstats-triage-bad-sessions
  slug: rtcstats-triage-bad-sessions
- name: rtcstats
  slug: rtcstats
slug: rtcstats
tags:
- WebRTC
- Observability
- Monitoring
- Debugging
- Real-Time Communication
- Video
- Voice
- Artificial Intelligence
- MCP
- Developer Tools
website: https://www.rtcstats.com/
---
