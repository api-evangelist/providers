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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Indicative US personal auto insurance pricing API for Nevada consumers.
  name: Nevada Insurance API
  slug: nevada-insurance-api
- baseURL: https://nevadaautoquotes.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'Nevada Insurance: Indicative US personal auto insurance prices for AI agents acting on behalf of a consumer in Nevada, and a consented path to licensed agents. Call /v1/eligibility first. Read /v1/ter'
  name: Nevada Insurance Api API
  slug: nevada-insurance-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/nevadaautoquotes-com/rules/nevadaautoquotes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nevadaautoquotes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nevadaautoquotes-com/conformance/nevadaautoquotes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevadaautoquotes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nevadaautoquotes-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nevadaautoquotes-com/errors/nevadaautoquotes-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nevadaautoquotes-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/nevadaautoquotes-com/llms/nevadaautoquotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevadaautoquotes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nevadaautoquotes-com/a2a/nevadaautoquotes-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nevadaautoquotes-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/nevadaautoquotes-com/mcp/nevadaautoquotes-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nevadaautoquotes-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nevadaautoquotes-com/mcp/nevadaautoquotes-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nevadaautoquotes-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nevadaautoquotes-com/well-known/nevadaautoquotes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nevadaautoquotes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nevadaautoquotes-com/hosts/nevadaautoquotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nevadaautoquotes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nevadaautoquotes-com/vendors/nevadaautoquotes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nevadaautoquotes-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nevadaautoquotes-com/security/nevadaautoquotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevadaautoquotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nevadaautoquotes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nevadaautoquotes.com/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://nevadaautoquotes.com/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nevadaautoquotes.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nevadaautoquotes.com/v1/terms
- group: commercial
  href: https://artifacts.apis.io/nevadaautoquotes-com/terms/nevadaautoquotes-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nevadaautoquotes-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nevadaautoquotes-com/privacy/nevadaautoquotes-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nevadaautoquotes-com-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://nevadaautoquotes.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Nevada Auto Quotes provides indicative personal auto insurance pricing for consumers in Nevada. The platform aggregates rates from multiple licensed insurers and presents them to AI agents and end‑users without requiring personal contact details upfront. Users can compare quotes across carriers, and licensed agents may follow up with full quotes after consent. The service operates under Nevada state regulations and aims to simplify auto insurance shopping through a transparent, consent‑driven interface.
layout: provider
mcp_servers:
- description: Remote MCP server at nevadaautoquotes.com.
  name: nevadaautoquotes-com MCP Server
  slug: nevadaautoquotes-com-mcp-yml
modified: '2026-10-30'
name: nevadaautoquotes-com
nav: Providers
network: true
overview: 'nevadaautoquotes-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Nevada Insurance Api API, and 1 more. Tagged areas include Company, Auto Insurance, Nevada, Quotes, and Artificial Intelligence.


  The nevadaautoquotes-com catalog on APIs.io includes 1 Spectral governance ruleset.


  nevadaautoquotes-com''s developer surface includes documentation, API reference, and 18 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: nevadaautoquotes-com API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: nevadaautoquotes-com-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 16.6
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 40.7
    developer_ergonomics: 22.6
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nevadaautoquotes-com/nevadaautoquotes-com-2026-11-03T140141.png
security:
- kind: domain-security
  name: nevadaautoquotes-com Domain Security
  slug: nevadaautoquotes-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nevadaautoquotes-com
tags:
- Company
- Auto Insurance
- Nevada
- Quotes
- Artificial Intelligence
website: https://nevadaautoquotes.com/
---
