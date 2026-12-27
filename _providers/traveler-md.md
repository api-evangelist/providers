---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: TravelAI Solutions Inc. Agentic Access
  operation_count: 8
  slug: traveler-md-agentic-access
  summary_line: 8 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mcp.traveler.md
  baseurl_source: declared
  description: Machine-readable metadata documents.
  name: TravelAI Solutions Inc. Discovery API
  slug: traveler-md-discovery-api
- baseURL: https://mcp.traveler.md
  baseurl_source: declared
  description: Model Context Protocol endpoint.
  name: TravelAI Solutions Inc. MCP API
  slug: traveler-md-mcp-api
- baseURL: https://mcp.traveler.md
  baseurl_source: declared
  description: Authorization server endpoints.
  name: TravelAI Solutions Inc. OAuth API
  slug: traveler-md-oauth-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/traveler-md/capabilities/traveler-md-capability-edges.yml
  title: TravelAI Solutions Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/traveler-md-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/traveler-md/agentic-access/traveler-md-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traveler-md-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/traveler-md/rules/traveler-md-rules.yml
  title: ''
  type: Spectral
  url: rules/traveler-md-rules.yml
- group: design
  href: https://artifacts.apis.io/traveler-md/json-ld/traveler-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traveler-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/traveler-md/vocabulary/traveler-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traveler-md-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traveler-md/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traveler-md/data-model/traveler-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traveler-md-data-model.yml
- group: auth
  href: https://artifacts.apis.io/traveler-md/authentication/traveler-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traveler-md-authentication.yml
- group: design
  href: https://artifacts.apis.io/traveler-md/errors/traveler-md-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traveler-md-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traveler-md/conformance/traveler-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traveler-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/traveler-md/llms/traveler-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traveler-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/traveler-md/well-known/traveler-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traveler-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/traveler-md/hosts/traveler-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/traveler-md-hosts.yml
- group: auth
  href: https://artifacts.apis.io/traveler-md/scopes/traveler-md-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/traveler-md-scopes.yml
- group: auth
  href: https://artifacts.apis.io/traveler-md/security/traveler-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traveler-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traveler.md/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.traveler.md
- group: docs
  title: ''
  type: Documentation
  url: https://docs.traveler.md
- group: docs
  title: ''
  type: APIReference
  url: https://traveler.md/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://traveler.md/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://traveler.md/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.traveler.md/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traveler.md/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traveler.md/privacy
created: '2026-11-26'
description: TravelAI Solutions Inc. operates Traveler.md, a portable memory layer for travel that lets travelers own and share their travel preferences, itineraries, and personal data across AI assistants and travel services. Built by TravelAI Solutions Inc. in British Columbia, Canada, the platform offers developers APIs to integrate personal travel memory into booking, recommendation, and concierge tools, emphasizing privacy, user consent, and data portability.
image: https://traveler.md/travelermd-og.jpg
jsonld:
- class_count: 8
  name: Traveler Md Context
  property_count: 32
  slug: traveler-md-context
layout: provider
modified: '2026-11-26'
name: TravelAI Solutions Inc.
nav: Providers
network: true
overview: 'TravelAI Solutions Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, MCP API, and OAuth API. Tagged areas include Travel, Artificial Intelligence, Memory, and Platform.


  The TravelAI Solutions Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TravelAI Solutions Inc.''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: TravelAI Solutions Inc. API Rules
  rule_count: 76
  severity_counts:
    error: 73
    hint: 0
    info: 2
    warn: 1
  slug: traveler-md-rules
scopes:
- name: TravelAI Solutions Inc. Scopes
  scope_count: 7
  slug: traveler-md-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.39
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TravelAI Solutions Inc. Authentication
  slug: traveler-md-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TravelAI Solutions Inc. Domain Security
  slug: traveler-md-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: traveler-md-oauth-authorization-flow
  slug: traveler-md-oauth-authorization-flow
  url: https://artifacts.apis.io/traveler-md/skills/traveler-md-oauth-authorization-flow.md
slug: traveler-md
tags:
- Travel
- Artificial Intelligence
- Memory
- Platform
website: https://traveler.md/
---
