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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Suede Agentic Access
  operation_count: 38
  slug: suedeai-ai-agentic-access
  summary_line: 38 operations · 16 acting
api_count: 2
apis:
- baseURL: https://agents.suedeai.ai
  baseurl_source: declared
  description: The A2a API from Suede, for a2a.
  name: Suede A2a API
  slug: suedeai-ai-a2a-api
- baseURL: https://agents.suedeai.ai
  baseurl_source: declared
  description: The Agents API from Suede, for agents.
  name: Suede Agents API
  slug: suedeai-ai-agents-api
- baseURL: https://agents.suedeai.ai
  baseurl_source: declared
  description: The Ap2 API from Suede, for ap2.
  name: Suede Ap2 API
  slug: suedeai-ai-ap2-api
- baseURL: https://agents.suedeai.ai
  baseurl_source: declared
  description: The Catalog API from Suede, for catalog.
  name: Suede Catalog API
  slug: suedeai-ai-catalog-api
- baseURL: https://agents.suedeai.ai
  baseurl_source: declared
  description: The Mcp API from Suede, for mcp.
  name: Suede MCP API
  slug: suedeai-ai-mcp-api
- baseURL: https://agents.suedeai.ai
  baseurl_source: declared
  description: The Services API from Suede, for services.
  name: Suede Services API
  slug: suedeai-ai-services-api
- baseURL: https://app.suedeai.ai
  baseurl_source: declared
  description: Suede music and media generation platform
  name: Suede Suede Labs API
  slug: suedeai-ai-suedelabs-api
- baseURL: https://agents.suedeai.ai
  baseurl_source: declared
  description: The .well Known API from Suede, for .well known.
  name: Suede .well Known API
  slug: suedeai-ai-well-known-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/suedeai-ai/capabilities/suedeai-ai-capability-edges.yml
  title: Suede Business Capability Map
  type: CapabilityMap
  url: capabilities/suedeai-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/suedeai-ai/agentic-access/suedeai-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/suedeai-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/suedeai-ai/plans/suedeai-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/suedeai-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/suedeai-ai/rules/suedeai-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/suedeai-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/suedeai-ai/json-ld/suedeai-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suedeai-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/suedeai-ai/vocabulary/suedeai-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suedeai-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/suedeai-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/suedeai-ai/data-model/suedeai-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suedeai-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/suedeai-ai/conventions/suedeai-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/suedeai-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/suedeai-ai/conventions/suedeai-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suedeai-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/suedeai-ai/errors/suedeai-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/suedeai-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/suedeai-ai/conformance/suedeai-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suedeai-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suedeai-ai/llms/suedeai-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suedeai-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/suedeai-ai/a2a/suedeai-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/suedeai-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/suedeai-ai/mcp/suedeai-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/suedeai-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/suedeai-ai/well-known/suedeai-ai-fretpulse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suedeai-ai-fretpulse-security.txt
- group: auth
  href: https://artifacts.apis.io/suedeai-ai/well-known/suedeai-ai-agents-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suedeai-ai-agents-security.txt
- group: agent
  href: https://artifacts.apis.io/suedeai-ai/well-known/suedeai-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suedeai-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/suedeai-ai/hosts/suedeai-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suedeai-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/suedeai-ai/vendors/suedeai-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suedeai-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suedeai.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://suedeai.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suedeai.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://suedeai.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://suedeai.ai/press
- group: start
  title: ''
  type: Login
  url: https://agents.suedeai.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Suede-AI
- group: company
  title: ''
  type: Blog
  url: https://suedeai.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.suedeai.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.suedeai.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/suedeai-ai/authentication/suedeai-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/suedeai-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/suedeai-ai/security/suedeai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suedeai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suedeai.ai/
created: '2026-11-25'
description: Suede, founded in 2024 in West Palm Beach, Florida, provides AI engineering, custom software, business automation, and digital marketing services. It builds AI agents and white‑label agent platforms for agencies, and offers GEO, AEO and SEO to improve AI search visibility for businesses worldwide.
image: https://suedeai.ai/opengraph-image
json_schemas:
- name: A2ASendMessageRequest
  property_count: 1
  slug: suedeai-ai-a2-asend-message-request
- name: Catalog
  property_count: 5
  slug: suedeai-ai-catalog
- name: CuratedServiceCatalog
  property_count: 9
  slug: suedeai-ai-curated-service-catalog
- name: ResourceRunEnvelope
  property_count: 3
  slug: suedeai-ai-resource-run-envelope
- name: RunRequest
  property_count: 4
  slug: suedeai-ai-run-request
- name: RunResult
  property_count: 10
  slug: suedeai-ai-run-result
jsonld:
- class_count: 11
  name: Suedeai Ai Context
  property_count: 41
  slug: suedeai-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at suedeai.ai.
  name: Suede MCP Server
  slug: suedeai-ai-mcp-yml
modified: '2026-11-25'
name: Suede
nav: Providers
network: true
overview: 'Suede publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including A2a API, Agents API, Ap2 API, and 5 more. Tagged areas include AI Engineering, Digital Marketing, White‑Label Platforms, Search Optimization, and Business Automation.


  The Suede catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Suede''s developer surface includes support, pricing, engineering blog, documentation, API reference, authentication, and 27 more developer resources.'
plans:
- name: Suede Plans Pricing
  plan_count: 14
  slug: suedeai-ai-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Suede API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 7
    warn: 6
  slug: suedeai-ai-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.9
    developer_ergonomics: 36.6
    discoverability: 86.7
    operational_transparency: 14.3
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Suede Authentication
  slug: suedeai-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Suede Domain Security
  slug: suedeai-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: suedeai-ai-generate-image
  slug: suedeai-ai-generate-image
  url: https://artifacts.apis.io/suedeai-ai/skills/suedeai-ai-generate-image.md
- name: suedeai-ai-send-and-run-agent
  slug: suedeai-ai-send-and-run-agent
  url: https://artifacts.apis.io/suedeai-ai/skills/suedeai-ai-send-and-run-agent.md
slug: suedeai-ai
tags:
- AI Engineering
- Digital Marketing
- White‑Label Platforms
- Search Optimization
- Business Automation
- Agency Services
website: https://suedeai.ai/
---
