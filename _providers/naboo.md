---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.uvi.io/blog/
- group: auth
  href: https://artifacts.apis.io/naboo/security/naboo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naboo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.naboo.ai/
- group: start
  title: ''
  type: Login
  url: https://app.naboo.ai
- group: auth
  href: https://artifacts.apis.io/naboo/security/naboo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/naboo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.naboo.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naboo.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naboo.ai/terms-of-use.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/naboo-ai
- group: agent
  href: https://artifacts.apis.io/naboo/llms/naboo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naboo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/naboo/terms/naboo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/naboo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/naboo/privacy/naboo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naboo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/naboo/eligibility/naboo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/naboo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/naboo/ai-preferences/naboo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/naboo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/naboo/data-license/naboo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/naboo-data-license.yml
created: '2026-07-17'
description: 'Naboo is Reasoning Layer infrastructure for enterprise AI agents, built on a Decision Graph that models how a company actually decides, ships, and unblocks - who decided what, what triggered each decision, what blocks it, and what depends on it - across code, tickets, pull requests, docs, Slack, runtime, and internal services. Any AI agent in the organization queries the graph in GraphQL, or through an MCP server that turns plain intent into a structured query, and gets a structured answer instead of a list of search results. Naboo deploys on-premise or in a customer VPC with zero data egress, integrates with any LLM (OpenAI, Anthropic, Llama, Mistral) and agentic framework (LangChain, AutoGen, CrewAI), and enforces existing role-based access controls at retrieval time. Founded in 2023 by Gilad Salinger (CEO) and Dror Wolmer (CTO), with production customers Global-E (NASDAQ: GLBE) and Melio.'
image: https://www.naboo.ai/naboo-logo.svg
layout: provider
modified: '2026-10-06'
name: Naboo
nav: Providers
network: true
overview: 'Naboo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Knowledge Graph, and Reasoning Layer.


  Naboo''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naboo/naboo-2026-08-07T184604.png
security:
- kind: domain-security
  name: Naboo Domain Security
  slug: naboo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Naboo Trust Center
  slug: naboo-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, GDPR, HIPAA, Penetration Testing
slug: naboo
tags:
- Company
- Artificial Intelligence
- AI Agents
- Knowledge Graph
- Reasoning Layer
- GraphQL
- MCP
- Enterprise Software
- Developer Infrastructure
- RAG
website: https://www.naboo.ai/
---
