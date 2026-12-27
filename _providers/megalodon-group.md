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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Pairdock Agentic Access
  operation_count: 6
  slug: megalodon-group-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: Remote stateless Streamable HTTP MCP server exposing the Pairdock tools (company duplicate check, sample and paid test datasets, web scrape, and memory put/get/search/delete). Discovery and free calls
  name: Pairdock MCP Server
  slug: pairdock-mcp
- description: 'Free Agent2Agent JSON-RPC agent that accepts raw CSV with a name header and 2-10 rows, or the words sample or catalog, and returns duplicate decisions, labeled synthetic examples or the Pairdock tool '
  name: Pairdock CRM Duplicate Checker (A2A)
  slug: pairdock-a2a
- baseURL: https://aisystems.megalodon.group
  baseurl_source: declared
  description: The Company Pairs.sample.json API from Pairdock, for company pairs.sample.json.
  name: Pairdock Company Pairs.sample.json API
  slug: megalodon-group-company-pairs-sample-json-api
- baseURL: https://aisystems.megalodon.group
  baseurl_source: declared
  description: The crm API from Pairdock, for crm.
  name: Pairdock CRM API
  slug: megalodon-group-crm-api
- baseURL: https://aisystems.megalodon.group
  baseurl_source: declared
  description: The markdown API from Pairdock, for markdown.
  name: Pairdock Markdown API
  slug: megalodon-group-markdown-api
- baseURL: https://aisystems.megalodon.group
  baseurl_source: declared
  description: The memory API from Pairdock, for memory.
  name: Pairdock Memory API
  slug: megalodon-group-memory-api
- baseURL: https://aisystems.megalodon.group
  baseurl_source: declared
  description: The transcription API from Pairdock, for transcription.
  name: Pairdock Transcription API
  slug: megalodon-group-transcription-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/megalodon-group/agentic-access/megalodon-group-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/megalodon-group-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/megalodon-group/rate-limits/megalodon-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/megalodon-group-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/megalodon-group/plans/megalodon-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/megalodon-group-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/megalodon-group/rules/megalodon-group-rules.yml
  title: ''
  type: Spectral
  url: rules/megalodon-group-rules.yml
- group: design
  href: https://artifacts.apis.io/megalodon-group/vocabulary/megalodon-group-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/megalodon-group-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/megalodon-group/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/megalodon-group/conventions/megalodon-group-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/megalodon-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/megalodon-group/conventions/megalodon-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/megalodon-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/megalodon-group/errors/megalodon-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/megalodon-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/megalodon-group/conformance/megalodon-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/megalodon-group-conformance.yml
- group: agent
  href: https://artifacts.apis.io/megalodon-group/llms/megalodon-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/megalodon-group-llms.txt
- group: other
  href: https://artifacts.apis.io/megalodon-group/a2a/megalodon-group-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/megalodon-group-a2a.yml
- group: build
  href: https://artifacts.apis.io/megalodon-group/mcp/megalodon-group-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/megalodon-group-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/megalodon-group/mcp/megalodon-group-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/megalodon-group-mcp.yml
- group: agent
  href: https://artifacts.apis.io/megalodon-group/well-known/megalodon-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/megalodon-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/megalodon-group/hosts/megalodon-group-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/megalodon-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/megalodon-group/integrations/megalodon-group-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/megalodon-group-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/megalodon-group/authentication/megalodon-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/megalodon-group-authentication.yml
- group: auth
  href: https://artifacts.apis.io/megalodon-group/security/megalodon-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/megalodon-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://megalodon.group/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aisystems.megalodon.group/
- group: docs
  title: ''
  type: Documentation
  url: https://aisystems.megalodon.group/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://aisystems.megalodon.group/connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://megalodon.group/privacy-policy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://megalodon.group/privacy-policy.html
created: '2026-12-23'
description: Pairdock is an agent-facing API product run on the aisystems host of Megalodon Group (Megalodon CRM), an IT consulting, business-automation and AI-agent company based in Batumi, Georgia. Pairdock checks CSV company lists for duplicate records across English, Russian and Georgian names, domains and registration numbers before CRM import, sells labeled synthetic entity-resolution test data, converts public static web pages to Markdown and JSON, provides persistent key-value and vector memory for agents, and transcribes English and Russian audio. It is exposed as a REST API with a published OpenAPI contract, a remote Streamable HTTP MCP server and an A2A agent, with paid calls settled per request in USDC on Base via x402 v2.
layout: provider
mcp_servers:
- description: Remote MCP server at aisystems.megalodon.group over streamable HTTP; 8 tools listed.
  name: Pairdock MCP Server
  slug: group-megalodon-aisystems-pairdock
modified: '2026-12-23'
name: Pairdock
nav: Providers
network: true
overview: 'Pairdock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Company Pairs.sample.json API, CRM API, Markdown API, and 4 more. Tagged areas include Company, CRM, Deduplication, Entity Resolution, and Web Scraping.


  The Pairdock catalog on APIs.io includes 1 Spectral governance ruleset.


  Pairdock''s developer surface includes authentication, documentation, getting-started guide, and 22 more developer resources.'
plans:
- name: Pairdock Plans Pricing
  plan_count: 6
  slug: megalodon-group-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Pairdock Rate Limits
  slug: megalodon-group-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pairdock API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 5
    warn: 1
  slug: megalodon-group-rules
score:
  band: developing
  composite: 45.4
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
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 24.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 54.7
    developer_ergonomics: 43.6
    discoverability: 81.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pairdock Authentication
  slug: megalodon-group-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pairdock Domain Security
  slug: megalodon-group-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: check-crm-duplicates
  slug: megalodon-group-check-crm-duplicates
  url: https://artifacts.apis.io/megalodon-group/skills/megalodon-group-check-crm-duplicates.md
- name: scrape-and-remember
  slug: megalodon-group-scrape-and-remember
  url: https://artifacts.apis.io/megalodon-group/skills/megalodon-group-scrape-and-remember.md
- name: transcribe-audio
  slug: megalodon-group-transcribe-audio
  url: https://artifacts.apis.io/megalodon-group/skills/megalodon-group-transcribe-audio.md
slug: megalodon-group
tags:
- Company
- CRM
- Deduplication
- Entity Resolution
- Web Scraping
- Agent Memory
- Transcription
- MCP
- A2A
- x402
- Agent-Native
website: https://megalodon.group/
---
