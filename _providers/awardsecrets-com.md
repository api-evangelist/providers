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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AwardSecrets Agentic Access
  operation_count: 3
  slug: awardsecrets-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 2
apis:
- baseURL: https://awardsecrets.com
  baseurl_source: declared
  description: The Api.php API from AwardSecrets — 1 operation(s) for api.php.
  name: AwardSecrets Api.php API
  slug: awardsecrets-com-api-php-api
- baseURL: https://awardsecrets.com
  baseurl_source: declared
  description: The Points.php API from AwardSecrets — 1 operation(s) for points.php.
  name: AwardSecrets Points.php API
  slug: awardsecrets-com-points-php-api
- baseURL: https://awardsecrets.com
  baseurl_source: declared
  description: The Points X402.php API from AwardSecrets — 1 operation(s) for points x402.php.
  name: AwardSecrets Points X402.php API
  slug: awardsecrets-com-points-x402-php-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/awardsecrets-com/json-ld/awardsecrets-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awardsecrets-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/awardsecrets-com/errors/awardsecrets-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/awardsecrets-com-problem-types.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://awardsecrets.com/agents
- group: design
  href: https://artifacts.apis.io/awardsecrets-com/vocabulary/awardsecrets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awardsecrets-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/awardsecrets-com/data-model/awardsecrets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awardsecrets-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/awardsecrets-com/agentic-access/awardsecrets-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awardsecrets-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/awardsecrets-com/plans/awardsecrets-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awardsecrets-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/awardsecrets-com/rules/awardsecrets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/awardsecrets-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/awardsecrets-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/awardsecrets-com/changelog/awardsecrets-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/awardsecrets-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/awardsecrets-com/authentication/awardsecrets-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awardsecrets-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/awardsecrets-com/conformance/awardsecrets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awardsecrets-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awardsecrets-com/llms/awardsecrets-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awardsecrets-com-llms.txt
- group: other
  href: https://artifacts.apis.io/awardsecrets-com/a2a/awardsecrets-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/awardsecrets-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/awardsecrets-com/mcp/awardsecrets-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/awardsecrets-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/awardsecrets-com/mcp/awardsecrets-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/awardsecrets-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/awardsecrets-com/well-known/awardsecrets-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awardsecrets-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/awardsecrets-com/hosts/awardsecrets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awardsecrets-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/awardsecrets-com/security/awardsecrets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awardsecrets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awardsecrets.com/
- group: docs
  title: ''
  type: Documentation
  url: https://awardsecrets.com/api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://awardsecrets.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awardsecrets.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awardsecrets.com/privacy
- group: commercial
  href: https://artifacts.apis.io/awardsecrets-com/terms/awardsecrets-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awardsecrets-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/awardsecrets-com/privacy/awardsecrets-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/awardsecrets-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/awardsecrets-com/eligibility/awardsecrets-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/awardsecrets-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/awardsecrets-com/ai-preferences/awardsecrets-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/awardsecrets-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/awardsecrets-com/data-license/awardsecrets-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/awardsecrets-com-data-license.yml
created: '2026-11-02'
description: AwardSecrets is an AI‑powered award flight search engine and data service that helps travelers find business and first‑class award seats across 60+ airlines using points from major programs. Operated by MetroSpaces LLC, it offers a live GDS‑connected inventory, points pricing, and AI‑driven recommendations. The platform provides a REST API and MCP tool for developers and AI agents, with tiered subscription plans starting at $49/month. It delivers answers on how to book flights with points, ranking loyalty programmes by published award‑chart price, showing transfer paths, taxes, surcharges, and where to check seat availability. The service includes a free sandbox with limited queries and paid plans for higher usage, and supports integration with AI agents via MCP tools.
finops:
- has_sources: true
  method: derived
  name: AwardSecrets Finops
  primary_unit: ''
  service_category: ''
  slug: awardsecrets-com-finops
  template: true
image: https://awardsecrets.com/og-image.png
json_schemas:
- name: SearchRequest
  property_count: 0
  slug: awardsecrets-com-search-request
- name: SearchResponse
  property_count: 0
  slug: awardsecrets-com-search-response
jsonld:
- class_count: 8
  name: Awardsecrets Com Context
  property_count: 75
  slug: awardsecrets-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at awardsecrets.com requiring an API key.
  name: AwardSecrets MCP Server
  slug: awardsecrets-com-mcp-yml
modified: '2026-11-02'
name: AwardSecrets
nav: Providers
network: true
overview: 'AwardSecrets publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Api.php API, Points.php API, and Points X402.php API. Tagged areas include Travel, Awards, Flights, Points, and Company.


  The AwardSecrets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AwardSecrets'' developer surface includes getting-started guide, changelog, authentication, documentation, pricing, and 24 more developer resources.'
plans:
- name: AwardSecrets Plans Pricing
  plan_count: 3
  slug: awardsecrets-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: AwardSecrets API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: awardsecrets-com-rules
scopes:
- name: AwardSecrets Scopes
  scope_count: 0
  slug: awardsecrets-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.49
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.9
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 39.8
    discoverability: 81.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AwardSecrets Authentication
  slug: awardsecrets-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AwardSecrets Domain Security
  slug: awardsecrets-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search-award-availability
  slug: awardsecrets-com-search_award_availability
slug: awardsecrets-com
tags:
- Travel
- Awards
- Flights
- Points
- Company
website: https://awardsecrets.com/
---
