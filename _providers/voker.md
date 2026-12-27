---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Voker Agentic Access
  operation_count: 9
  slug: voker-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- baseURL: https://evals.voker.ai/api/v1
  baseurl_source: declared
  description: The Agents API from Voker, for agents.
  name: Voker Agents API
  slug: voker-agents-api
- baseURL: https://evals.voker.ai/api/v1
  baseurl_source: declared
  description: The Events API from Voker, for events.
  name: Voker Events API
  slug: voker-events-api
- baseURL: https://evals.voker.ai/api/v1
  baseurl_source: declared
  description: The Fingerprints API from Voker, for fingerprints.
  name: Voker Fingerprints API
  slug: voker-fingerprints-api
- baseURL: https://evals.voker.ai/api/v1
  baseurl_source: declared
  description: The People API from Voker, for people.
  name: Voker People API
  slug: voker-people-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/voker/agentic-access/voker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voker-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/voker/plans/voker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voker-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voker/rules/voker-rules.yml
  title: ''
  type: Spectral
  url: rules/voker-rules.yml
- group: design
  href: https://artifacts.apis.io/voker/json-ld/voker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voker-context.jsonld
- group: design
  href: https://artifacts.apis.io/voker/vocabulary/voker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voker-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voker/data-model/voker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voker-data-model.yml
- group: operate
  href: https://artifacts.apis.io/voker/changelog/voker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voker-changelog.yml
- group: design
  href: https://artifacts.apis.io/voker/conventions/voker-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/voker-conventions.yml
- group: design
  href: https://artifacts.apis.io/voker/conventions/voker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voker-conventions.yml
- group: auth
  href: https://artifacts.apis.io/voker/authentication/voker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voker-authentication.yml
- group: design
  href: https://artifacts.apis.io/voker/lifecycle/voker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voker-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voker/errors/voker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voker/conformance/voker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voker-conformance.yml
- group: other
  href: https://artifacts.apis.io/voker/overlays/voker-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/voker-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/voker/llms/voker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voker-llms.txt
- group: other
  href: https://artifacts.apis.io/voker/a2a/voker-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/voker-a2a.yml
- group: build
  href: https://artifacts.apis.io/voker/mcp/voker-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/voker-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/voker/mcp/voker-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voker-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voker/well-known/voker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voker-well-known.yml
- group: other
  href: https://artifacts.apis.io/voker/hosts/voker-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voker-hosts.yml
- group: build
  href: https://artifacts.apis.io/voker/integrations/voker-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voker-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voker/vendors/voker-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voker-vendors.yml
- group: build
  href: https://artifacts.apis.io/voker/packages/voker-packages.yml
  title: ''
  type: SDKs
  url: packages/voker-packages.yml
- group: build
  href: https://artifacts.apis.io/voker/packages/voker-packages.yml
  title: ''
  type: Packages
  url: packages/voker-packages.yml
- group: auth
  href: https://artifacts.apis.io/voker/security/voker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voker.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voker.ai/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.voker.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.voker.ai/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.voker.ai/resources/changelog
- group: company
  title: ''
  type: Blog
  url: https://voker.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://voker.ai/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voker.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voker.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voker-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Voker_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@VokerAI
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/A6hTXfvufu
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://voker.ai/privacy
created: '2026-12-24'
description: Voker (operated by Invoke Labs, Inc., Y Combinator-backed) is an agent analytics platform for product teams shipping AI agents. A drop-in Python or TypeScript SDK wraps OpenAI, Anthropic, Gemini and Vercel AI SDK clients so every LLM call is recorded as an event tied to an agent, agent version, session and end user, and Voker automatically annotates sessions with user intents, corrections and resolutions, summarizes agents and people, tracks token cost and generates Smart Skills from correction patterns. A REST API exposes the same event, people, agent, agent-version and fingerprint resources.
json_schemas:
- name: Agent
  property_count: 5
  slug: voker-agent
- name: AgentVersion
  property_count: 5
  slug: voker-agent-version
- name: CreateAgentVersionPayload
  property_count: 2
  slug: voker-create-agent-version-payload
- name: CreateEventPayload
  property_count: 7
  slug: voker-create-event-payload
- name: CreateFingerprintPayload
  property_count: 12
  slug: voker-create-fingerprint-payload
- name: Person
  property_count: 3
  slug: voker-person
jsonld:
- class_count: 18
  name: Voker Context
  property_count: 36
  slug: voker-context
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server for the Voker documentation (served by the Mintlify docs platform). It searches and reads the public Voker docs and accepts docs feedback; it does not call the Vok
  name: Voker documentation MCP server
  slug: voker
modified: '2026-12-24'
name: Voker
nav: Providers
network: true
overview: 'Voker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agents API, Events API, Fingerprints API, and 1 more. Tagged areas include Company, AI Agents, Agent Analytics, LLM Observability, and Analytics.


  The Voker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voker''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Voker Plans Pricing
  plan_count: 4
  slug: voker-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Voker Rate Limits
  slug: voker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Voker API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: voker-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.89
  coverage:
    artifact_dirs: 28
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Voker Authentication
  slug: voker-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Voker Domain Security
  slug: voker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: voker-create-agent-with-version
  slug: voker-create-agent-with-version
  url: https://artifacts.apis.io/voker/skills/voker-create-agent-with-version.md
- name: voker-manage-agent-versions
  slug: voker-manage-agent-versions
  url: https://artifacts.apis.io/voker/skills/voker-manage-agent-versions.md
- name: voker-manage-people
  slug: voker-manage-people
  url: https://artifacts.apis.io/voker/skills/voker-manage-people.md
- name: voker-track-agent-event
  slug: voker-track-agent-event
  url: https://artifacts.apis.io/voker/skills/voker-track-agent-event.md
slug: voker
tags:
- Company
- AI Agents
- Agent Analytics
- LLM Observability
- Analytics
- Artificial Intelligence
- SDK
website: https://voker.ai
---
