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
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Resonance Agentic Access
  operation_count: 5
  slug: rsnc-network-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.rsnc.network
  baseurl_source: declared
  description: Track customer events and trigger rewards
  name: Resonance Events API
  slug: rsnc-network-events-api
- baseURL: https://api.rsnc.network
  baseurl_source: declared
  description: Execute gasless transactions
  name: Resonance Gas Relayer API
  slug: rsnc-network-gas-relayer-api
- baseURL: https://api.rsnc.network
  baseurl_source: declared
  description: System health and diagnostics
  name: Resonance Health API
  slug: rsnc-network-health-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/rsnc-network/capabilities/rsnc-network-capability-edges.yml
  title: Resonance Business Capability Map
  type: CapabilityMap
  url: capabilities/rsnc-network-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rsnc-network/agentic-access/rsnc-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rsnc-network-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rsnc-network/rules/rsnc-network-rules.yml
  title: ''
  type: Spectral
  url: rules/rsnc-network-rules.yml
- group: design
  href: https://artifacts.apis.io/rsnc-network/json-ld/rsnc-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rsnc-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/rsnc-network/vocabulary/rsnc-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rsnc-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rsnc-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rsnc-network/data-model/rsnc-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rsnc-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/rsnc-network/errors/rsnc-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rsnc-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rsnc-network/conformance/rsnc-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rsnc-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rsnc-network/llms/rsnc-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rsnc-network-llms.txt
- group: other
  href: https://artifacts.apis.io/rsnc-network/hosts/rsnc-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rsnc-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/rsnc-network/vendors/rsnc-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rsnc-network-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.rsnc.network/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RSNCNetwork
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rsnc.network/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rsnc.network/api/rest-api
- group: auth
  href: https://artifacts.apis.io/rsnc-network/authentication/rsnc-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rsnc-network-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rsnc-network/security/rsnc-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rsnc-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rsnc.network/
- group: docs
  title: ''
  type: Documentation
  url: https://rsnc.network/about/
- group: company
  title: ''
  type: Blog
  url: https://rsnc.network/blog/
- group: operate
  title: ''
  type: Changelog
  url: https://rsnc.network/changelog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rsnc.network/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rsnc.network/terms/
created: '2026-11-24'
description: 'rsnc-network is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://rsnc.network/og-default.jpg
json_schemas:
- name: EventConfig
  property_count: 8
  slug: rsnc-network-event-config
- name: EventRequest
  property_count: 7
  slug: rsnc-network-event-request
- name: EventResponse
  property_count: 8
  slug: rsnc-network-event-response
- name: RelayRequest
  property_count: 6
  slug: rsnc-network-relay-request
- name: RelayResponse
  property_count: 8
  slug: rsnc-network-relay-response
jsonld:
- class_count: 7
  name: Rsnc Network Context
  property_count: 38
  slug: rsnc-network-context
layout: provider
modified: '2026-11-24'
name: Resonance
nav: Providers
network: true
overview: 'Resonance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Events API, Gas Relayer API, and Health API. Tagged areas include LiveOps, Avatars, and Blockchain.


  The Resonance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Resonance''s developer surface includes getting-started guide, API reference, authentication, documentation, engineering blog, changelog, and 18 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Resonance API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: rsnc-network-rules
score:
  band: developing
  composite: 41.0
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
    base: 41.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.02
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 43.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Resonance Authentication
  slug: rsnc-network-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Resonance Domain Security
  slug: rsnc-network-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: rsnc-network-main
  slug: rsnc-network-main
  url: https://artifacts.apis.io/rsnc-network/skills/rsnc-network-main.md
slug: rsnc-network
tags:
- LiveOps
- Avatars
- Blockchain
website: https://rsnc.network/
---
