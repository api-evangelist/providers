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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: NatalChart.AI Agentic Access
  operation_count: 17
  slug: natalchart-ai-agentic-access
  summary_line: 17 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.natalchart.ai
  baseurl_source: declared
  description: The All plans API from NatalChart.AI — 11 operation(s) for all plans.
  name: NatalChart.AI All plans API
  slug: natalchart-ai-all-plans-api
- baseURL: https://api.natalchart.ai
  baseurl_source: declared
  description: The Premium and MAX API from NatalChart.AI — 6 operation(s) for premium and max.
  name: NatalChart.AI Premium and MAX API
  slug: natalchart-ai-premium-and-max-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/natalchart-ai/agentic-access/natalchart-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/natalchart-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/natalchart-ai/plans/natalchart-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/natalchart-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/natalchart-ai/rules/natalchart-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/natalchart-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/natalchart-ai/json-ld/natalchart-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/natalchart-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/natalchart-ai/vocabulary/natalchart-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/natalchart-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/natalchart-ai/data-model/natalchart-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/natalchart-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/natalchart-ai/errors/natalchart-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/natalchart-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/natalchart-ai/conformance/natalchart-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/natalchart-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/natalchart-ai/llms/natalchart-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/natalchart-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/natalchart-ai/mcp/natalchart-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/natalchart-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/natalchart-ai/hosts/natalchart-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/natalchart-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/natalchart-ai/vendors/natalchart-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/natalchart-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.natalchart.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.natalchart.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.natalchart.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.natalchart.ai/press
- group: docs
  title: ''
  type: APIReference
  url: https://www.natalchart.ai/developers
- group: auth
  href: https://artifacts.apis.io/natalchart-ai/authentication/natalchart-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/natalchart-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/natalchart-ai/security/natalchart-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natalchart-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://natalchart.ai/
created: '2026-11-19'
description: NatalChart.AI provides free AI-generated natal charts using the Swiss Ephemeris for precise astrological calculations. Users can input birth details to receive a detailed chart interpretation, with AI narration that explains aspects, houses, and planetary positions. The service offers calculators, compatibility tools, and various astrology resources, all powered by a combination of traditional ephemeris data and modern language models.
image: https://www.natalchart.ai/opengraph-image?v=2
json_schemas:
- name: Birth
  property_count: 5
  slug: natalchart-ai-birth
jsonld:
- class_count: 2
  name: Natalchart Ai Context
  property_count: 6
  slug: natalchart-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.natalchart.ai.
  name: NatalChart.AI MCP Server
  slug: natalchart-ai-mcp-yml
modified: '2026-11-19'
name: NatalChart.AI
nav: Providers
network: true
overview: 'NatalChart.AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: All plans API and Premium and MAX API. Tagged areas include Astrology, Artificial Intelligence, Charts, Free, and Swiss Ephemeris.


  The NatalChart.AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NatalChart.AI''s developer surface includes pricing, API reference, authentication, and 17 more developer resources.'
plans:
- name: NatalChart.AI Plans Pricing
  plan_count: 3
  slug: natalchart-ai-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: NatalChart.AI API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: natalchart-ai-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NatalChart.AI Authentication
  slug: natalchart-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NatalChart.AI Domain Security
  slug: natalchart-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: natalchart-ai
tags:
- Astrology
- Artificial Intelligence
- Charts
- Free
- Swiss Ephemeris
website: https://natalchart.ai/
---
