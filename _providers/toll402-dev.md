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
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAPI spec for Toll402 providing AI tool gateway
  name: Toll402 API
  slug: toll402-api
- baseURL: https://toll402.dev
  baseurl_source: declared
  description: 'The OpenRouter for AI-agent tools: one gateway, every capability, pay per call. Built-in tools, agent-forged tools, a global verified business directory, 2,944 provider API endpoints (SEO, social, enr'
  name: Toll402 Api API
  slug: toll402-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/toll402-dev/rules/toll402-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/toll402-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/toll402-dev/vocabulary/toll402-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toll402-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/toll402-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/toll402-dev/authentication/toll402-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toll402-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/toll402-dev/errors/toll402-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toll402-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toll402-dev/conformance/toll402-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toll402-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toll402-dev/llms/toll402-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toll402-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/toll402-dev/a2a/toll402-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/toll402-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/toll402-dev/well-known/toll402-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toll402-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/toll402-dev/hosts/toll402-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toll402-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toll402.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://toll402.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toll402.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/toll402/toll402/releases/download/v0.5.0-desktop/toll402-0.5.0.mcpb
- group: start
  title: ''
  type: GettingStarted
  url: https://toll402.dev/v1/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://toll402.dev/docs
- group: auth
  href: https://artifacts.apis.io/toll402-dev/security/toll402-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toll402-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toll402.dev/
created: '2026-11-26'
description: Toll402 provides an OpenRouter for AI-agent tools, offering a single gateway to a wide range of capabilities with pay-per-call pricing. It aggregates over 2,900 provider API endpoints across SEO, social, enrichment, advertising, market data, and AI generation, enabling agents to access diverse services without managing individual integrations. Payments are handled via USDC or prepaid credits, and no subscription is required. The platform includes a global verified business directory and supports both built-in and community-contributed tools.
layout: provider
modified: '2026-11-26'
name: Toll402
nav: Providers
network: true
overview: 'Toll402 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Artificial Intelligence, Payments, Tools, Directory, and Marketplace.


  The Toll402 catalog on APIs.io includes 1 Spectral governance ruleset.


  Toll402''s developer surface includes authentication, support, changelog, getting-started guide, API reference, and 13 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Toll402 API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 10
  slug: toll402-dev-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 41.2
    discoverability: 80.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Toll402 Authentication
  slug: toll402-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Toll402 Domain Security
  slug: toll402-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toll402-dev
tags:
- Artificial Intelligence
- Payments
- Tools
- Directory
- Marketplace
website: https://toll402.dev/
---
