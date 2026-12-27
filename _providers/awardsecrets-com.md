---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    mcp_registry_listing: listed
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AwardSecrets Agentic Access
  operation_count: 3
  slug: awardsecrets-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://awardsecrets.com
  baseurl_source: declared
  description: 'REST API that returns how to book a given flight with the points you hold: the best-value programme, miles one way, card and hotel transfer paths, taxes and surcharges, and where to check for seats, p'
  name: AwardSecrets Points API
  slug: awardsecrets-com-points-api
- description: Remote MCP server (streamable HTTP) exposing the how_to_book_with_points tool, which answers how to book a flight with points from published award charts; usable without a key under per-address limits
  name: AwardSecrets MCP Server
  slug: awardsecrets-com-mcp
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/awardsecrets-com/capabilities/awardsecrets-com-capability-edges.yml
  title: AwardSecrets Business Capability Map
  type: CapabilityMap
  url: capabilities/awardsecrets-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/awardsecrets-com/finops/awardsecrets-com-finops.yml
  title: ''
  type: FinOps
  url: finops/awardsecrets-com-finops.yml
- group: build
  href: https://artifacts.apis.io/awardsecrets-com/integrations/awardsecrets-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/awardsecrets-com-integration-edges.yml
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
description: 'AwardSecrets answers how to book a flight with points: name the flight and the points you hold, and it works out the best way to book it - which loyalty programme, how many credit card points or airline miles, how to transfer them, the taxes and carrier surcharges, and where to look for saver seats. Prices come from each programme''s published award chart; it does not check live seat availability and does not sell flights. Operated by MetroSpaces LLC (Austin, Texas), an ARC-accredited travel entity. Developers and agents reach it through a REST points API with Bearer API keys (Sandbox and Developer monthly plans), a pay-per-answer x402 endpoint settled in USDC on Base with no account, a remote MCP server exposing the how_to_book_with_points tool, and an A2A agent card.'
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
- name: PointsRequest
  property_count: 19
  slug: awardsecrets-com-points-request
- name: PointsResponse
  property_count: 7
  slug: awardsecrets-com-points-response
- name: SearchRequest
  property_count: 0
  slug: awardsecrets-com-search-request
- name: SearchResponse
  property_count: 0
  slug: awardsecrets-com-search-response
- name: X402PaidAnswer
  property_count: 6
  slug: awardsecrets-com-x402-paid-answer
jsonld:
- class_count: 8
  name: Awardsecrets Com Context
  property_count: 75
  slug: awardsecrets-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at awardsecrets.com requiring an API key; 1 tool listed.
  name: AwardSecrets MCP Server
  slug: awardsecrets-mcp-server
modified: '2026-12-02'
name: AwardSecrets
nav: Providers
network: true
overview: 'AwardSecrets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Points API, and 1 more. Tagged areas include Travel, Awards, Flights, Points, and Company.


  The AwardSecrets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AwardSecrets'' developer surface includes getting-started guide, changelog, authentication, documentation, pricing, and 27 more developer resources.'
plans:
- name: AwardSecrets Plans Pricing
  plan_count: 4
  slug: awardsecrets-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: AwardSecrets API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: awardsecrets-com-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.26
  coverage:
    artifact_dirs: 43
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 34.3
    discoverability: 81.7
    operational_transparency: 14.3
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
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/awardsecrets-com/awardsecrets-com-2026-12-08T193518.png
security:
- kind: authentication
  name: AwardSecrets Authentication
  slug: awardsecrets-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AwardSecrets Domain Security
  slug: awardsecrets-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AwardSecrets Vulnerability Disclosure
  slug: awardsecrets-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: how-to-book-with-points
  slug: awardsecrets-com-how-to-book-with-points
  url: https://artifacts.apis.io/awardsecrets-com/skills/awardsecrets-com-how-to-book-with-points.md
- name: search-award-availability
  slug: awardsecrets-com-search_award_availability
  url: https://artifacts.apis.io/awardsecrets-com/skills/awardsecrets-com-search_award_availability.md
slug: awardsecrets-com
tags:
- Travel
- Awards
- Flights
- Points
- Company
website: https://awardsecrets.com/
---
