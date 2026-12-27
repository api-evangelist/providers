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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AiVikings.ai Agentic Access
  operation_count: 3
  slug: aivikings-ai-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.aivikings.ai/pricing/v1
  baseurl_source: declared
  description: The Prices API from AiVikings.ai — 1 operation(s) for prices.
  name: AiVikings.ai Prices API
  slug: aivikings-ai-prices-api
- baseURL: https://api.aivikings.ai/pricing/v1
  baseurl_source: declared
  description: The Pricing API from AiVikings.ai — 1 operation(s) for pricing.
  name: AiVikings.ai Pricing API
  slug: aivikings-ai-pricing-api
- baseURL: https://api.aivikings.ai/pricing/v1
  baseurl_source: declared
  description: The Quote API from AiVikings.ai — 1 operation(s) for quote.
  name: AiVikings.ai Quote API
  slug: aivikings-ai-quote-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/aivikings-ai/agentic-access/aivikings-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aivikings-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aivikings-ai/rules/aivikings-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/aivikings-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/aivikings-ai/json-ld/aivikings-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aivikings-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/aivikings-ai/vocabulary/aivikings-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aivikings-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aivikings-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aivikings-ai/data-model/aivikings-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aivikings-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aivikings-ai/authentication/aivikings-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aivikings-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/aivikings-ai/errors/aivikings-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aivikings-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aivikings-ai/conformance/aivikings-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aivikings-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aivikings-ai/llms/aivikings-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivikings-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/aivikings-ai/a2a/aivikings-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aivikings-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/aivikings-ai/well-known/aivikings-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aivikings-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aivikings-ai/hosts/aivikings-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aivikings-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivikings-ai/vendors/aivikings-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aivikings-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://aivikings.ai/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aivikings.ai/
- group: operate
  title: ''
  type: Roadmap
  url: https://aivikings.ai/roadmap
- group: auth
  href: https://artifacts.apis.io/aivikings-ai/security/aivikings-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivikings-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aivikings.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aivikings.ai/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://aivikings.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://aivikings.ai/docs/rest/
- group: start
  title: ''
  type: GettingStarted
  url: https://aivikings.ai/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://aivikings.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://aivikings.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AIvikings
- group: commercial
  title: ''
  type: Pricing
  url: https://aivikings.ai/prices
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivikings.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivikings.ai/legal/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.aivikings.ai/register
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.aivikings.ai/mcp
- group: agent
  href: https://artifacts.apis.io/aivikings-ai/mcp/aivikings-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/aivikings-ai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/aivikings-ai/terms/aivikings-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aivikings-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aivikings-ai/privacy/aivikings-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aivikings-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aivikings-ai/eligibility/aivikings-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aivikings-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aivikings-ai/ai-preferences/aivikings-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aivikings-ai-ai-preferences.yml
created: '2026-11-01'
description: AiVikings.ai is an MCP‑native domain registrar that enables AI agents to check domain availability, register, renew, transfer, and manage DNS records directly from chat interfaces such as ChatGPT or Claude. The platform offers both MCP and REST APIs, free name‑check endpoints, and a pay‑as‑you‑go pricing model, allowing developers to integrate domain operations into autonomous workflows without leaving their AI environment. It supports worldwide TLDs, provides tools for nameserver configuration, and includes comprehensive documentation, quickstart guides, and pricing details, making domain lifecycle management seamless for AI‑driven applications.
image: https://aivikings.ai/aivikingslogo_2.png?v=20260907a
json_schemas:
- name: CatalogResponse
  property_count: 6
  slug: aivikings-ai-catalog-response
- name: DomainQuote
  property_count: 19
  slug: aivikings-ai-domain-quote
- name: HealthResponse
  property_count: 4
  slug: aivikings-ai-health-response
jsonld:
- class_count: 7
  name: Aivikings Ai Context
  property_count: 33
  slug: aivikings-ai-context
layout: provider
mcp_servers:
- description: First-party OAuth-protected remote MCP server
  name: AiVikings.ai MCP Server
  slug: mcp
modified: '2026-11-01'
name: AiVikings.ai
nav: Providers
network: true
overview: 'AiVikings.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Prices API, Pricing API, and Quote API. Tagged areas include Artificial Intelligence, Domain Registrar, MCP, REST API, and DNS.


  The AiVikings.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AiVikings.ai''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: AiVikings.ai Plans Pricing
  plan_count: 0
  slug: aivikings-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: AiVikings.ai Rate Limits
  slug: aivikings-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: AiVikings.ai API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: aivikings-ai-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 18.4
      score: 23.8
      weight: 0.15
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.3
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 52.6
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aivikings-ai/aivikings-ai-2026-12-08T191822.png
security:
- kind: authentication
  name: AiVikings.ai Authentication
  slug: aivikings-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AiVikings.ai Domain Security
  slug: aivikings-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: health
  slug: aivikings-ai-health
  url: https://artifacts.apis.io/aivikings-ai/skills/aivikings-ai-health.md
- name: prices
  slug: aivikings-ai-prices
  url: https://artifacts.apis.io/aivikings-ai/skills/aivikings-ai-prices.md
- name: quote
  slug: aivikings-ai-quote
  url: https://artifacts.apis.io/aivikings-ai/skills/aivikings-ai-quote.md
slug: aivikings-ai
tags:
- Artificial Intelligence
- Domain Registrar
- MCP
- REST API
- DNS
- Automation
website: https://aivikings.ai/
---
