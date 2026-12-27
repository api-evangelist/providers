---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (streamable HTTP, JSON-RPC, no authentication required per its server card) that lets AI agents ask Lymi, list marketplace categories, search and get Lymi.io Marketplace products, se
  name: Lymi.io MCP Server
  slug: lymi-mcp-server
- description: LYMI Marketplace API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: LYMI Marketplace API
  slug: lymi-io-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/lymi-io/plans/lymi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lymi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lymi-io/rules/lymi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lymi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lymi-io/json-ld/lymi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lymi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lymi-io/vocabulary/lymi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lymi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lymi-io/data-model/lymi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lymi-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/lymi-io/conventions/lymi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lymi-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lymi-io/authentication/lymi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lymi-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/lymi-io/lifecycle/lymi-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lymi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lymi-io/lifecycle/lymi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lymi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lymi-io/conformance/lymi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lymi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lymi-io/llms/lymi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lymi-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lymi-io/mcp/lymi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lymi-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lymi-io/well-known/lymi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lymi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lymi-io/hosts/lymi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lymi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/lymi-io/integrations/lymi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lymi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lymi-io/vendors/lymi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lymi-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://lymi.io/trust
- group: docs
  title: ''
  type: Documentation
  url: https://lymi.io/guides/ai-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://lymi.io/market/p/company-setup-and-pro-services-lead-agent-uae-ksa
- group: auth
  href: https://artifacts.apis.io/lymi-io/security/lymi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lymi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lymi.io/
- group: other
  title: ''
  type: Marketplace
  url: https://lymi.io/market
- group: company
  title: ''
  type: About
  url: https://lymi.io/world/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lymi.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lymi.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://lymi.io/llms.txt
- group: operate
  title: ''
  type: Support
  url: mailto:hello@lymi.io
created: '2026-12-24'
description: LYMI (Lymi.io) is an AI platform and marketplace run by an independent seller based in Morocco. It combines Lymi Chat, an assistant that routes questions across many third-party AI models (with its own LYMI 1 multi-model answer mode), a marketplace of AI agents, automations, AI apps, chatbots, MCP servers, templates and done-for-you AI services with buyer protection and pay-per-result offers, and Lymi Studio for building and selling AI products. It sells to people, businesses and AI agents, and advertises an MCP server for agents to search, try and buy marketplace products.
image: https://lymi.io/favicon.ico
json_schemas:
- name: PostPredictRequest
  property_count: 1
  slug: lymi-io-post-predict-request
jsonld:
- class_count: 1
  name: Lymi Io Context
  property_count: 1
  slug: lymi-io-context
layout: provider
mcp_servers:
- description: 'Lymi.io, the world of AI: ask Lymi anything, search and buy AI agents, automations, apps and digital products, try agents live.'
  name: LYMI Marketplace MCP Server
  slug: lymi
modified: '2026-12-24'
name: LYMI Marketplace
nav: Providers
network: true
overview: 'LYMI Marketplace is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Marketplace, and MCP.


  The LYMI Marketplace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LYMI Marketplace''s developer surface includes authentication, documentation, getting-started guide, support, and 23 more developer resources.'
plans:
- name: LYMI Marketplace Plans Pricing
  plan_count: 3
  slug: lymi-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: LYMI Marketplace Rate Limits
  slug: lymi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: LYMI Marketplace API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: lymi-io-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 17.9
      score: 21.7
      weight: 0.15
    base: 33.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 18.4
    developer_ergonomics: 37.2
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LYMI Marketplace Authentication
  slug: lymi-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LYMI Marketplace Domain Security
  slug: lymi-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lymi-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- Marketplace
- MCP
- Automation
- Chatbots
website: https://lymi.io/
---
