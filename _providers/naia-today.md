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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'API para Generative Engine Optimization (GEO): análise de visibilidade em motores de IA, geração de conteúdo, planos de execução, webhooks e MCP para Autopilot.'
  name: naia API
  slug: naia-api
- baseURL: https://naia.today/api/v1
  baseurl_source: declared
  description: 'API para Generative Engine Optimization (GEO): análise de visibilidade em motores de IA, geração de conteúdo, planos de execução, webhooks e MCP para Autopilot.'
  name: naia API V1 API
  slug: naia-api-v1-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/naia-today/plans/naia-today-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naia-today-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/naia-today/rules/naia-today-rules.yml
  title: ''
  type: Spectral
  url: rules/naia-today-rules.yml
- group: design
  href: https://artifacts.apis.io/naia-today/vocabulary/naia-today-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/naia-today-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/naia-today/security/naia-today-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/naia-today-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/naia-today/authentication/naia-today-authentication.yml
  title: ''
  type: Authentication
  url: authentication/naia-today-authentication.yml
- group: design
  href: https://artifacts.apis.io/naia-today/errors/naia-today-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/naia-today-problem-types.yml
- group: design
  href: https://artifacts.apis.io/naia-today/conformance/naia-today-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naia-today-conformance.yml
- group: agent
  href: https://artifacts.apis.io/naia-today/llms/naia-today-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naia-today-llms.txt
- group: other
  href: https://artifacts.apis.io/naia-today/a2a/naia-today-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/naia-today-a2a.yml
- group: agent
  href: https://artifacts.apis.io/naia-today/mcp/naia-today-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/naia-today-mcp.yml
- group: auth
  href: https://artifacts.apis.io/naia-today/well-known/naia-today-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/naia-today-security.txt
- group: agent
  href: https://artifacts.apis.io/naia-today/well-known/naia-today-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naia-today-well-known.yml
- group: other
  href: https://artifacts.apis.io/naia-today/hosts/naia-today-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naia-today-hosts.yml
- group: other
  href: https://artifacts.apis.io/naia-today/vendors/naia-today-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naia-today-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naia.today/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naia.today/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://naia.today/pricing
- group: start
  title: ''
  type: Login
  url: https://naia.today/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://naia.today/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.naia.today
- group: docs
  title: ''
  type: APIReference
  url: https://naia.today/llms.txt
- group: auth
  href: https://artifacts.apis.io/naia-today/security/naia-today-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/naia-today-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/naia-today/security/naia-today-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naia-today-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naia.today/
created: '2026-11-19'
description: Naia is an AI-native platform focused on the new era of organic visibility, offering GEO, SEO, AEO, and content generation tools. It helps brands be cited and recommended by major AI models like ChatGPT, Gemini, and Perplexity, providing 360-degree monitoring, analytics, and automated content creation for improved search and brand presence.
image: https://naia.today/home-preview/home3-agents-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at blog.naia.today.
  name: Naia MCP Server
  slug: naia-today-mcp-yml
modified: '2026-11-19'
name: Naia
nav: Providers
network: true
overview: 'Naia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Company, Artificial Intelligence, SEO, Geo, and Content.


  The Naia catalog on APIs.io includes 1 Spectral governance ruleset.


  Naia''s developer surface includes authentication, pricing, engineering blog, API reference, and 20 more developer resources.'
plans:
- name: Naia Plans Pricing
  plan_count: 4
  slug: naia-today-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Naia API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: naia-today-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 42.0
    developer_ergonomics: 30.2
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Naia Authentication
  slug: naia-today-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Naia Domain Security
  slug: naia-today-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Naia Vulnerability Disclosure
  slug: naia-today-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: naia-today
tags:
- Company
- Artificial Intelligence
- SEO
- Geo
- Content
- Marketing
website: https://naia.today/
---
