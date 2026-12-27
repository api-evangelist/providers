---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Lanesurf Agentic Access
  operation_count: 36
  slug: lanesurf-agentic-access
  summary_line: 36 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://agent.lanesurf.com
  baseurl_source: declared
  description: Lanesurf Agent API provides endpoints for AI agents to manage freight loads and carrier interactions.
  name: Lanesurf Agent API
  slug: lanesurf-agent-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/lanesurf/agentic-access/lanesurf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lanesurf-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lanesurf/rate-limits/lanesurf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lanesurf-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/rules/lanesurf-rules.yml
  title: ''
  type: Spectral
  url: rules/lanesurf-rules.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/json-ld/lanesurf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lanesurf-context.jsonld
- group: design
  href: https://artifacts.apis.io/lanesurf/vocabulary/lanesurf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lanesurf-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lanesurf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/data-model/lanesurf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lanesurf-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lanesurf/changelog/lanesurf-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lanesurf-changelog.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/conventions/lanesurf-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lanesurf-conventions.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/conventions/lanesurf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lanesurf-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lanesurf/security/lanesurf-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lanesurf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lanesurf/authentication/lanesurf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lanesurf-authentication.yml
- group: operate
  href: https://artifacts.apis.io/lanesurf/lifecycle/lanesurf-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lanesurf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/lifecycle/lanesurf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lanesurf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/errors/lanesurf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lanesurf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lanesurf/conformance/lanesurf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lanesurf-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lanesurf/llms/lanesurf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lanesurf-llms.txt
- group: other
  href: https://artifacts.apis.io/lanesurf/a2a/lanesurf-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lanesurf-a2a.yml
- group: auth
  href: https://artifacts.apis.io/lanesurf/well-known/lanesurf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lanesurf-security.txt
- group: agent
  href: https://artifacts.apis.io/lanesurf/well-known/lanesurf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lanesurf-well-known.yml
- group: other
  href: https://artifacts.apis.io/lanesurf/hosts/lanesurf-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lanesurf-hosts.yml
- group: other
  href: https://artifacts.apis.io/lanesurf/vendors/lanesurf-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lanesurf-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lanesurf.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lanesurf.com/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lanesurf.com/api-reference/broker-setup/your-brokerages-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lanesurf.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lanesurf.com/api-reference
- group: auth
  href: https://artifacts.apis.io/lanesurf/security/lanesurf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lanesurf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lanesurf/security/lanesurf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lanesurf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lanesurf.com/
created: '2026-12-20'
description: Lanesurf provides an AI-powered freight brokerage platform that automates carrier sales outreach via calls, emails, and texts. The service enables shippers to book loads within minutes by leveraging a fleet of AI agents that negotiate rates and secure capacity, streamlining the logistics workflow and reducing manual effort for freight operations.
image: https://www.lanesurf.com/images/og.png
json_schemas:
- name: CarrierLoad
  property_count: 16
  slug: lanesurf-carrier-load
- name: LoadFields
  property_count: 15
  slug: lanesurf-load-fields
- name: LoadPatch
  property_count: 15
  slug: lanesurf-load-patch
- name: LoadStatus
  property_count: 12
  slug: lanesurf-load-status
- name: PostLoadResult
  property_count: 8
  slug: lanesurf-post-load-result
- name: TruckInput
  property_count: 9
  slug: lanesurf-truck-input
jsonld:
- class_count: 38
  name: Lanesurf Context
  property_count: 122
  slug: lanesurf-context
layout: provider
modified: '2026-12-20'
name: Lanesurf
nav: Providers
network: true
overview: 'Lanesurf is listed with 1 API on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Company, Artificial Intelligence, Freight, Logistics, and Brokerage.


  The Lanesurf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lanesurf''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, and 25 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 9
  name: Lanesurf Rate Limits
  slug: lanesurf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Lanesurf API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 9
  slug: lanesurf-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.19
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lanesurf Authentication
  slug: lanesurf-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lanesurf Domain Security
  slug: lanesurf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lanesurf Vulnerability Disclosure
  slug: lanesurf-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: lanesurf-authentication-signup
  slug: lanesurf-authentication-signup
  url: https://artifacts.apis.io/lanesurf/skills/lanesurf-authentication-signup.md
- name: lanesurf-create-load
  slug: lanesurf-create-load
  url: https://artifacts.apis.io/lanesurf/skills/lanesurf-create-load.md
- name: lanesurf-manage-carrier-lanes
  slug: lanesurf-manage-carrier-lanes
  url: https://artifacts.apis.io/lanesurf/skills/lanesurf-manage-carrier-lanes.md
- name: lanesurf-manage-carrier-truck
  slug: lanesurf-manage-carrier-truck
  url: https://artifacts.apis.io/lanesurf/skills/lanesurf-manage-carrier-truck.md
- name: lanesurf-search-and-bid-load
  slug: lanesurf-search-and-bid-load
  url: https://artifacts.apis.io/lanesurf/skills/lanesurf-search-and-bid-load.md
slug: lanesurf
tags:
- Company
- Artificial Intelligence
- Freight
- Logistics
- Brokerage
website: https://www.lanesurf.com/
---
