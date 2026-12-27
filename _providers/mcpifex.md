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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides an MCP gateway with API key authentication as described in the documentation.
  name: MCPifex API
  slug: mcpifex-api-2
- description: 'Amdose API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-18); not the provider''s own document.'
  name: Amdose API
  slug: mcpifex-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/mcpifex/capabilities/mcpifex-capability-edges.yml
  title: Amdose Business Capability Map
  type: CapabilityMap
  url: capabilities/mcpifex-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mcpifex/plans/mcpifex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpifex-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpifex/rules/mcpifex-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpifex-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpifex/json-ld/mcpifex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpifex-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpifex/vocabulary/mcpifex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpifex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcpifex/data-model/mcpifex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpifex-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mcpifex/authentication/mcpifex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpifex-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcpifex/conformance/mcpifex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpifex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpifex/llms/mcpifex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpifex-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpifex/hosts/mcpifex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpifex-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpifex/vendors/mcpifex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpifex-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/McpiFex
- group: auth
  href: https://artifacts.apis.io/mcpifex/security/mcpifex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpifex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpifex.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.mcpifex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mcpifex.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://mcpifex.com/docs/api-keys-and-authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://mcpifex.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mcpifex.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpifex.com/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://portal.mcpifex.com/en/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpifex.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpifex.com/privacy.html
- group: commercial
  href: https://artifacts.apis.io/mcpifex/terms/mcpifex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mcpifex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mcpifex/privacy/mcpifex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcpifex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mcpifex/eligibility/mcpifex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mcpifex-eligibility.yml
coverage:
  checked: '2026-10-18'
  detail: No OpenAPI or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: 0
    url: https://api.mcpifex.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: Amdose, operating as MCPifex, provides a hosted MCP server marketplace and gateway that consolidates multiple tool integrations into a single endpoint. It offers a registry of MCP servers with detailed capabilities, pricing plans, and documentation, enabling AI agents to connect to various data sources securely and efficiently. The platform emphasizes scoped keys, easy configuration, and comprehensive monitoring for AI-driven workflows.
image: https://mcpifex.com/og.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: mcpifex-post-mcp-request
jsonld:
- class_count: 1
  name: Mcpifex Context
  property_count: 4
  slug: mcpifex-context
layout: provider
modified: '2026-10-18'
name: Amdose
nav: Providers
network: true
overview: 'Amdose is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Marketplace, AI Agents, and Integration.


  The Amdose catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amdose''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Amdose Plans Pricing
  plan_count: 3
  slug: mcpifex-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Amdose API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: mcpifex-rules
score:
  band: developing
  composite: 40.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 39.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.16
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 20.9
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 40.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpifex/mcpifex-2026-11-03T135406.png
security:
- kind: authentication
  name: Amdose Authentication
  slug: mcpifex-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Amdose Domain Security
  slug: mcpifex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcpifex
tags:
- Company
- MCP
- Marketplace
- AI Agents
- Integration
website: https://mcpifex.com/
---
