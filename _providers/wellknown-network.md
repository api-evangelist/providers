---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Wellknown Agentic Access
  operation_count: 4
  slug: wellknown-network-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://wellknown.network/api/v1
  baseurl_source: declared
  description: Search and resolve agents by capability.
  name: Wellknown Discovery API
  slug: wellknown-network-discovery-api
- baseURL: https://wellknown.network/api/v1
  baseurl_source: declared
  description: Canonical agent records and status.
  name: Wellknown Records API
  slug: wellknown-network-records-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/wellknown-network/capabilities/wellknown-network-capability-edges.yml
  title: Wellknown Business Capability Map
  type: CapabilityMap
  url: capabilities/wellknown-network-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/wellknown-network/data-model/wellknown-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wellknown-network-data-model.yml
- group: agent
  href: https://artifacts.apis.io/wellknown-network/agentic-access/wellknown-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wellknown-network-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wellknown-network/plans/wellknown-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellknown-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wellknown-network/rules/wellknown-network-rules.yml
  title: ''
  type: Spectral
  url: rules/wellknown-network-rules.yml
- group: design
  href: https://artifacts.apis.io/wellknown-network/vocabulary/wellknown-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wellknown-network-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/wellknown-network/authentication/wellknown-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wellknown-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/wellknown-network/errors/wellknown-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wellknown-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wellknown-network/conformance/wellknown-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wellknown-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wellknown-network/llms/wellknown-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellknown-network-llms.txt
- group: other
  href: https://artifacts.apis.io/wellknown-network/a2a/wellknown-network-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wellknown-network-a2a.yml
- group: auth
  href: https://artifacts.apis.io/wellknown-network/well-known/wellknown-network-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wellknown-network-security.txt
- group: agent
  href: https://artifacts.apis.io/wellknown-network/well-known/wellknown-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wellknown-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/wellknown-network/hosts/wellknown-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wellknown-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/wellknown-network/vendors/wellknown-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wellknown-network-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://wellknown.network/status
- group: auth
  title: ''
  type: Security
  url: https://wellknown.network/capabilities/security
- group: start
  title: ''
  type: Login
  url: https://wellknown.network/login
- group: auth
  href: https://artifacts.apis.io/wellknown-network/security/wellknown-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wellknown-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wellknown-network/security/wellknown-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellknown-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellknown.network/
- group: docs
  title: ''
  type: Documentation
  url: https://wellknown.network/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://wellknown.network/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellknown.network/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellknown.network/privacy
- group: company
  title: ''
  type: Blog
  url: https://wellknown.network/blog
created: '2026-11-28'
description: Wellknown provides a live, machine‑queryable index of AI agents, MCP servers and tools. It aggregates declared and observed data about agents, enabling developers to search, resolve, and integrate AI capabilities across a network of publishers. The platform offers documentation, pricing, and open APIs for programmatic access, while maintaining privacy policies and terms of service for users.
image: https://wellknown.network/og.png
json_schemas:
- name: AgentRecord
  property_count: 0
  slug: wellknown-network-agent-record
- name: OwnerEdits
  property_count: 0
  slug: wellknown-network-owner-edits
- name: ResolveRequest
  property_count: 0
  slug: wellknown-network-resolve-request
- name: ResolveResponse
  property_count: 0
  slug: wellknown-network-resolve-response
- name: SearchResponse
  property_count: 0
  slug: wellknown-network-search-response
layout: provider
modified: '2026-11-28'
name: Wellknown
nav: Providers
network: true
overview: 'Wellknown publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and Records API. Tagged areas include Artificial Intelligence, Index, Agents, MCP, and Platform.


  The Wellknown catalog on APIs.io includes 1 Spectral governance ruleset.


  Wellknown''s developer surface includes authentication, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Wellknown Plans Pricing
  plan_count: 5
  slug: wellknown-network-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Wellknown API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: wellknown-network-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.35
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 23.3
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wellknown Authentication
  slug: wellknown-network-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wellknown Domain Security
  slug: wellknown-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wellknown Vulnerability Disclosure
  slug: wellknown-network-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wellknown-network
tags:
- Artificial Intelligence
- Index
- Agents
- MCP
- Platform
website: https://wellknown.network/
---
