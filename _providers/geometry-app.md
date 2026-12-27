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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Machine-Readable JSON endpoint providing deterministic date data.
  name: Geometry MCP
  slug: geometry-mcp
- baseURL: https://api.geometry.app
  baseurl_source: declared
  description: 'Geometry API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Geometry API
  slug: geometry-app-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/geometry-app/plans/geometry-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geometry-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/geometry-app/rules/geometry-app-rules.yml
  title: ''
  type: Spectral
  url: rules/geometry-app-rules.yml
- group: design
  href: https://artifacts.apis.io/geometry-app/vocabulary/geometry-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geometry-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/geometry-app/conventions/geometry-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geometry-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/geometry-app/authentication/geometry-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geometry-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/geometry-app/conformance/geometry-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geometry-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geometry-app/llms/geometry-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geometry-app-llms.txt
- group: other
  href: https://artifacts.apis.io/geometry-app/a2a/geometry-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/geometry-app-a2a.yml
- group: other
  href: https://artifacts.apis.io/geometry-app/hosts/geometry-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geometry-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/geometry-app/vendors/geometry-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geometry-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geometry.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geometry.app/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://geometry.app/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.geometry.app/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geometry.app/
- group: auth
  href: https://artifacts.apis.io/geometry-app/security/geometry-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geometry-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geometry.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.geometry.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.geometry.app/.well-known/skills/index.json
coverage:
  checked: '2026-11-09'
  detail: Provider documentation is markdown without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.geometry.app/quickstart.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Geometry provides deterministic date JSON for AI builders and RAG applications. The service returns consistent calendar data, moon phases, seasons, and retrograde information for any date between 1900 and 2100. It offers a free tier with usage limits and paid plans for higher volume. The platform is built by Goqo Labs LLC and includes an MCP (Machine-Readable JSON) endpoint for easy integration with Claude, ChatGPT, Gemini, and other AI models.
layout: provider
modified: '2026-11-09'
name: Geometry
nav: Providers
network: true
overview: 'Geometry is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Date, JSON, RAG, and Calendar.


  The Geometry catalog on APIs.io includes 1 Spectral governance ruleset.


  Geometry''s developer surface includes authentication, pricing, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Geometry Plans Pricing
  plan_count: 2
  slug: geometry-app-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Geometry API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: geometry-app-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 13.0
    developer_ergonomics: 38.8
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geometry-app/geometry-app-2026-12-08T212011.png
security:
- kind: authentication
  name: Geometry Authentication
  slug: geometry-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Geometry Domain Security
  slug: geometry-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geometry-app
tags:
- Artificial Intelligence
- Date
- JSON
- RAG
- Calendar
website: https://geometry.app/
---
