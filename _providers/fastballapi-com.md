---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: fastballapi-com Agentic Access
  operation_count: 20
  slug: fastballapi-com-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Basic lookup API from fastballapi-com — 5 operation(s) for basic lookup.
  name: fastballapi-com Basic lookup API
  slug: fastballapi-com-basic-lookup-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Multi-table API from fastballapi-com — 5 operation(s) for multi-table.
  name: fastballapi-com Multi Table API
  slug: fastballapi-com-multi-table-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Static reference API from fastballapi-com — 2 operation(s) for static reference.
  name: fastballapi-com Static reference API
  slug: fastballapi-com-static-reference-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Stats + aggregation API from fastballapi-com — 7 operation(s) for stats + aggregation.
  name: fastballapi-com Stats + aggregation API
  slug: fastballapi-com-stats-aggregation-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Time-series API from fastballapi-com — 1 operation(s) for time-series.
  name: fastballapi-com Time Series API
  slug: fastballapi-com-time-series-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/agentic-access/fastballapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastballapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fastballapi-com/rate-limits/fastballapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastballapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastballapi-com/plans/fastballapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastballapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/rules/fastballapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fastballapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/vocabulary/fastballapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastballapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/conventions/fastballapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fastballapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/conventions/fastballapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fastballapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fastballapi-com/authentication/fastballapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastballapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/errors/fastballapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastballapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/conformance/fastballapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastballapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/llms/fastballapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastballapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/fastballapi-com/mcp/fastballapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fastballapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/mcp/fastballapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fastballapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/well-known/fastballapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastballapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/hosts/fastballapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastballapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/vendors/fastballapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastballapi-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://fastballapi.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://fastballapi.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://fastballapi.com/dashboard/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fastballapi.com/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://fastballapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/fastballapi-com/security/fastballapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastballapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastballapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fastballapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fastballapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastballapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastballapi.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://fastballapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://fastballapi.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://fastballapi.com/docs
- group: commercial
  href: https://artifacts.apis.io/fastballapi-com/terms/fastballapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastballapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/privacy/fastballapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fastballapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/eligibility/fastballapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fastballapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fastballapi-com/ai-preferences/fastballapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fastballapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fastballapi-com/data-license/fastballapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fastballapi-com-data-license.yml
created: '2026-10-30'
description: FastballAPI provides a comprehensive baseball data API offering MLB and college baseball statistics, play‑by‑play details, pitch data, and betting odds. Since 2015 it serves developers with both REST endpoints and a Model Context Protocol (MCP) server, delivering real‑time game information, historical records, and analytical tools across 20 distinct endpoints. The service includes tiered pricing, a free credit tier, and extensive documentation to help integrate baseball data into apps, analytics platforms, and betting services.
finops:
- has_sources: true
  method: derived
  name: fastballapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: fastballapi-com-finops
  template: true
image: https://fastballapi.com/opengraph-image?8a6b7f7b7786f567
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fastballapi.com requiring an API key.
  name: fastballapi-com MCP Server
  slug: fastballapi-com-mcp-yml
modified: '2026-10-30'
name: fastballapi-com
nav: Providers
network: true
overview: 'fastballapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Basic lookup API, Multi Table API, Static reference API, and 2 more. Tagged areas include Baseball, Sports, Data, and MLB.


  The fastballapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  fastballapi-com''s developer surface includes authentication, support, sandbox, changelog, documentation, pricing, signup flow, and 29 more developer resources.'
plans:
- name: fastballapi-com Plans Pricing
  plan_count: 4
  slug: fastballapi-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: fastballapi-com Rate Limits
  slug: fastballapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: fastballapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: fastballapi-com-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.42
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.8
    catalog_earned_first_party: 20.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 56.4
    discoverability: 66.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fastballapi-com/fastballapi-com-2026-11-03T131858.png
security:
- kind: authentication
  name: fastballapi-com Authentication
  slug: fastballapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fastballapi-com Domain Security
  slug: fastballapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: fastballapi-com-get-game-skill
  slug: fastballapi-com-get-game-skill
slug: fastballapi-com
tags:
- Baseball
- Sports
- Data
- MLB
website: https://fastballapi.com/
---
