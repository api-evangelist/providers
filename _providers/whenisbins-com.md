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
  band: agent-native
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
    idempotency: verified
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: WhenIsBins Agentic Access
  operation_count: 11
  slug: whenisbins-com-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://whenisbins.com/v1
  baseurl_source: declared
  description: The Addresses API from WhenIsBins — 1 operation(s) for addresses.
  name: WhenIsBins Addresses API
  slug: whenisbins-com-addresses-api
- baseURL: https://whenisbins.com/v1
  baseurl_source: declared
  description: The Calendar Url API from WhenIsBins — 1 operation(s) for calendar url.
  name: WhenIsBins Calendar Url API
  slug: whenisbins-com-calendar-url-api
- baseURL: https://whenisbins.com/v1
  baseurl_source: declared
  description: The Councils API from WhenIsBins — 1 operation(s) for councils.
  name: WhenIsBins Councils API
  slug: whenisbins-com-councils-api
- baseURL: https://whenisbins.com/v1
  baseurl_source: declared
  description: The Lookups API from WhenIsBins — 3 operation(s) for lookups.
  name: WhenIsBins Lookups API
  slug: whenisbins-com-lookups-api
- baseURL: https://whenisbins.com/v1
  baseurl_source: declared
  description: The Schedules API from WhenIsBins — 3 operation(s) for schedules.
  name: WhenIsBins Schedules API
  slug: whenisbins-com-schedules-api
- baseURL: https://whenisbins.com/v1
  baseurl_source: declared
  description: The Waste Types API from WhenIsBins — 1 operation(s) for waste types.
  name: WhenIsBins Waste Types API
  slug: whenisbins-com-waste-types-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/whenisbins-com/capabilities/whenisbins-com-capability-edges.yml
  title: WhenIsBins Business Capability Map
  type: CapabilityMap
  url: capabilities/whenisbins-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/whenisbins-com/agentic-access/whenisbins-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whenisbins-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/whenisbins-com/rules/whenisbins-com-rules.yml
  title: ''
  type: Spectral
  url: rules/whenisbins-com-rules.yml
- group: design
  href: https://artifacts.apis.io/whenisbins-com/json-ld/whenisbins-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whenisbins-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/whenisbins-com/vocabulary/whenisbins-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whenisbins-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/whenisbins-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whenisbins-com/data-model/whenisbins-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whenisbins-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/whenisbins-com/conventions/whenisbins-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/whenisbins-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/whenisbins-com/conventions/whenisbins-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/whenisbins-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/whenisbins-com/errors/whenisbins-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whenisbins-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whenisbins-com/conformance/whenisbins-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whenisbins-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whenisbins-com/llms/whenisbins-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whenisbins-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/whenisbins-com/mcp/whenisbins-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whenisbins-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/whenisbins-com/hosts/whenisbins-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whenisbins-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/whenisbins-com/authentication/whenisbins-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whenisbins-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whenisbins-com/security/whenisbins-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whenisbins-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whenisbins.com/
- group: docs
  title: ''
  type: Documentation
  url: https://whenisbins.com/v1/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whenisbins.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://whenisbins.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whenisbins.com/termsofuse
created: '2026-11-28'
description: 'whenisbins-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://whenisbins.com/assets/whenisbins-social-card.png
json_schemas:
- name: CandidateList
  property_count: 9
  slug: whenisbins-com-candidate-list
- name: CompactSchedule
  property_count: 19
  slug: whenisbins-com-compact-schedule
- name: Council
  property_count: 7
  slug: whenisbins-com-council
- name: LookupRequest
  property_count: 8
  slug: whenisbins-com-lookup-request
- name: Lookup
  property_count: 12
  slug: whenisbins-com-lookup
- name: Schedule
  property_count: 18
  slug: whenisbins-com-schedule
jsonld:
- class_count: 19
  name: Whenisbins Com Context
  property_count: 95
  slug: whenisbins-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at whenisbins.com.
  name: WhenIsBins MCP Server
  slug: whenisbins-com-mcp-yml
modified: '2026-11-28'
name: WhenIsBins
nav: Providers
network: true
overview: 'WhenIsBins publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Addresses API, Calendar Url API, Councils API, and 3 more. Tagged areas include Company, Bin Collection, United Kingdom, and Waste.


  The WhenIsBins catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WhenIsBins'' developer surface includes authentication, documentation, support, and 18 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: WhenIsBins API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 6
    warn: 3
  slug: whenisbins-com-rules
score:
  band: thin
  composite: 35.1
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
    base: 35.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.11
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 27.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
security:
- kind: authentication
  name: WhenIsBins Authentication
  slug: whenisbins-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WhenIsBins Domain Security
  slug: whenisbins-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: whenisbins-com-get-collection-schedule
  slug: whenisbins-com-get-collection-schedule
  url: https://artifacts.apis.io/whenisbins-com/skills/whenisbins-com-get-collection-schedule.md
slug: whenisbins-com
tags:
- Company
- Bin Collection
- United Kingdom
- Waste
website: https://whenisbins.com/
---
