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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Намери Ми Дом Agentic Access
  operation_count: 4
  slug: namerimidom-bg-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://namerimidom.bg/api/v1
  baseurl_source: declared
  description: The Search API from Намери Ми Дом — 1 operation(s) for search.
  name: Намери Ми Дом Search API
  slug: namerimidom-bg-search-api
- baseURL: https://namerimidom.bg/api/v1
  baseurl_source: declared
  description: The Searches API from Намери Ми Дом — 2 operation(s) for searches.
  name: Намери Ми Дом Searches API
  slug: namerimidom-bg-searches-api
- baseURL: https://namerimidom.bg/api/v1
  baseurl_source: declared
  description: The Users API from Намери Ми Дом — 1 operation(s) for users.
  name: Намери Ми Дом Users API
  slug: namerimidom-bg-users-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/namerimidom-bg/capabilities/namerimidom-bg-capability-edges.yml
  title: Намери Ми Дом Business Capability Map
  type: CapabilityMap
  url: capabilities/namerimidom-bg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/namerimidom-bg/agentic-access/namerimidom-bg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namerimidom-bg-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/namerimidom-bg/rules/namerimidom-bg-rules.yml
  title: ''
  type: Spectral
  url: rules/namerimidom-bg-rules.yml
- group: agent
  href: https://artifacts.apis.io/namerimidom-bg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/namerimidom-bg/conformance/namerimidom-bg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namerimidom-bg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namerimidom-bg/llms/namerimidom-bg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namerimidom-bg-llms.txt
- group: agent
  href: https://artifacts.apis.io/namerimidom-bg/mcp/namerimidom-bg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/namerimidom-bg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/namerimidom-bg/well-known/namerimidom-bg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namerimidom-bg-well-known.yml
- group: other
  href: https://artifacts.apis.io/namerimidom-bg/hosts/namerimidom-bg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namerimidom-bg-hosts.yml
- group: other
  href: https://artifacts.apis.io/namerimidom-bg/vendors/namerimidom-bg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namerimidom-bg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/namerimidom-bg/authentication/namerimidom-bg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namerimidom-bg-authentication.yml
- group: auth
  href: https://artifacts.apis.io/namerimidom-bg/security/namerimidom-bg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namerimidom-bg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namerimidom.bg/
- group: docs
  title: ''
  type: Documentation
  url: https://namerimidom.bg/api
- group: docs
  title: ''
  type: APIReference
  url: https://namerimidom.bg/api/v1/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namerimidom.bg/obshti-uslovia
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namerimidom.bg/poveritelnost
created: '2026-11-19'
description: Намери Ми Дом (namerimidom.bg) is a Bulgarian real‑estate platform that uses an AI‑powered personal broker to help users find homes. The service aggregates listings from verified agencies, offers a conversational AI assistant (VictorAI) to understand user preferences, and provides tools for buying, renting, and managing property searches. It supports multiple languages and offers a mobile app for on‑the‑go access, aiming to simplify the home‑search process with AI‑driven recommendations and free user profiles.
layout: provider
mcp_servers:
- description: Remote MCP server at namerimidom.bg requiring an API key.
  name: Намери Ми Дом MCP Server
  slug: namerimidom-bg-mcp-yml
modified: '2026-11-19'
name: Намери Ми Дом
nav: Providers
network: true
overview: 'Намери Ми Дом publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Search API, Searches API, and Users API. Tagged areas include Real Estate, Artificial Intelligence, Property Search, Bulgaria, and Marketplace.


  The Намери Ми Дом catalog on APIs.io includes 1 Spectral governance ruleset.


  Намери Ми Дом''s developer surface includes authentication, documentation, API reference, and 14 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Намери Ми Дом API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: namerimidom-bg-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bulgaria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Намери Ми Дом Authentication
  slug: namerimidom-bg-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Намери Ми Дом Domain Security
  slug: namerimidom-bg-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: namerimidom-bg-search-and-save
  slug: namerimidom-bg-search-and-save
  url: https://artifacts.apis.io/namerimidom-bg/skills/namerimidom-bg-search-and-save.md
slug: namerimidom-bg
tags:
- Real Estate
- Artificial Intelligence
- Property Search
- Bulgaria
- Marketplace
website: https://namerimidom.bg/
---
