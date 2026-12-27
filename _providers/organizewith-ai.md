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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Organize with AI Agentic Access
  operation_count: 7
  slug: organizewith-ai-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://index.organizewith.ai
  baseurl_source: declared
  description: The Assets API from Organize with AI — 1 operation(s) for assets.
  name: Organize with AI Assets API
  slug: organizewith-ai-assets-api
- baseURL: https://index.organizewith.ai
  baseurl_source: declared
  description: The Health API from Organize with AI — 1 operation(s) for health.
  name: Organize with AI Health API
  slug: organizewith-ai-health-api
- baseURL: https://index.organizewith.ai
  baseurl_source: declared
  description: The Mcp API from Organize with AI — 1 operation(s) for mcp.
  name: Organize with AI MCP API
  slug: organizewith-ai-mcp-api
- baseURL: https://index.organizewith.ai
  baseurl_source: declared
  description: The .well Known API from Organize with AI — 1 operation(s) for .well known.
  name: Organize with AI .well Known API
  slug: organizewith-ai-well-known-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/organizewith-ai/capabilities/organizewith-ai-capability-edges.yml
  title: Organize with AI Business Capability Map
  type: CapabilityMap
  url: capabilities/organizewith-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/organizewith-ai/agentic-access/organizewith-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/organizewith-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/organizewith-ai/plans/organizewith-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/organizewith-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/organizewith-ai/rules/organizewith-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/organizewith-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/organizewith-ai/json-ld/organizewith-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/organizewith-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/organizewith-ai/vocabulary/organizewith-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/organizewith-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/organizewith-ai/data-model/organizewith-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/organizewith-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/organizewith-ai/cli/organizewith-ai-cli.yml
  title: ''
  type: CLI
  url: cli/organizewith-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/organizewith-ai/authentication/organizewith-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/organizewith-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/organizewith-ai/errors/organizewith-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/organizewith-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/organizewith-ai/conformance/organizewith-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/organizewith-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/organizewith-ai/llms/organizewith-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/organizewith-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/organizewith-ai/well-known/organizewith-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/organizewith-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/organizewith-ai/hosts/organizewith-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/organizewith-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/organizewith-ai/vendors/organizewith-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/organizewith-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/organizewith-ai/security/organizewith-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/organizewith-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://organizewith.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://organizewith.ai/en/
- group: docs
  title: ''
  type: APIReference
  url: https://organizewith.ai/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://organizewith.ai/en/guides/cli-getting-started
- group: operate
  title: ''
  type: Support
  url: https://organizewith.ai/en/guides/what-is-owai
- group: commercial
  title: ''
  type: Pricing
  url: https://organizewith.ai/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://organizewith.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://organizewith.ai/en/privacy
created: '2026-11-20'
description: Organize with AI provides a private AI-powered photo and video organizer that runs locally without requiring cloud accounts. Users can search, tag, and group media using visual meaning, people, dates, and locations. Optional cloud access adds OneDrive integration and cross‑device search, while the core MCP server enables offline AI assistants. The platform emphasizes privacy, keeping original media on the user’s device and offering a no‑account, offline‑first experience.
image: https://organizewith.ai/og.webp
json_schemas:
- name: JsonRpcMessage
  property_count: 4
  slug: organizewith-ai-json-rpc-message
- name: JsonRpcResponse
  property_count: 0
  slug: organizewith-ai-json-rpc-response
jsonld:
- class_count: 3
  name: Organizewith Ai Context
  property_count: 5
  slug: organizewith-ai-context
layout: provider
modified: '2026-11-20'
name: Organize with AI
nav: Providers
network: true
overview: 'Organize with AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assets API, Health API, MCP API, and 1 more. Tagged areas include Photo Organization, video organization, AI Search, cloud indexing, and MCP integration.


  The Organize with AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Organize with AI''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
plans:
- name: Organize with AI Plans Pricing
  plan_count: 12
  slug: organizewith-ai-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Organize with AI API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: organizewith-ai-rules
score:
  band: developing
  composite: 47.7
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
    base: 47.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.1
    developer_ergonomics: 53.5
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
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
  name: Organize with AI Authentication
  slug: organizewith-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Organize with AI Domain Security
  slug: organizewith-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: organizewith-ai
tags:
- Photo Organization
- video organization
- AI Search
- cloud indexing
- MCP integration
- OneDrive integration
- Apple Photos integration
website: https://organizewith.ai/
---
