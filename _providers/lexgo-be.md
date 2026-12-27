---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: lexgo-be Agentic Access
  operation_count: 6
  slug: lexgo-be-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://www.lexgo.be
  baseurl_source: declared
  description: The Events API from lexgo-be — 2 operation(s) for events.
  name: lexgo-be Events API
  slug: lexgo-be-events-api
- baseURL: https://www.lexgo.be
  baseurl_source: declared
  description: The Functions API from lexgo-be — 1 operation(s) for functions.
  name: lexgo-be Functions API
  slug: lexgo-be-functions-api
- baseURL: https://www.lexgo.be
  baseurl_source: declared
  description: The Jobs API from lexgo-be — 2 operation(s) for jobs.
  name: lexgo-be Jobs API
  slug: lexgo-be-jobs-api
- baseURL: https://www.lexgo.be
  baseurl_source: declared
  description: The Taxonomies API from lexgo-be — 1 operation(s) for taxonomies.
  name: lexgo-be Taxonomies API
  slug: lexgo-be-taxonomies-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/lexgo-be/capabilities/lexgo-be-capability-edges.yml
  title: lexgo-be Business Capability Map
  type: CapabilityMap
  url: capabilities/lexgo-be-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lexgo-be/agentic-access/lexgo-be-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lexgo-be-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lexgo-be/rate-limits/lexgo-be-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lexgo-be-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lexgo-be/rules/lexgo-be-rules.yml
  title: ''
  type: Spectral
  url: rules/lexgo-be-rules.yml
- group: design
  href: https://artifacts.apis.io/lexgo-be/json-ld/lexgo-be-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lexgo-be-context.jsonld
- group: design
  href: https://artifacts.apis.io/lexgo-be/vocabulary/lexgo-be-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lexgo-be-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lexgo-be/data-model/lexgo-be-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lexgo-be-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lexgo-be/lifecycle/lexgo-be-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lexgo-be-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lexgo-be/lifecycle/lexgo-be-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lexgo-be-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lexgo-be/errors/lexgo-be-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lexgo-be-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lexgo-be/conformance/lexgo-be-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexgo-be-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lexgo-be/llms/lexgo-be-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexgo-be-llms.txt
- group: agent
  href: https://artifacts.apis.io/lexgo-be/well-known/lexgo-be-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexgo-be-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexgo-be/hosts/lexgo-be-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexgo-be-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexgo-be/vendors/lexgo-be-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexgo-be-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lexgo.be/nl/gebruiksvoorwaarden
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lexgo.be/nl/privacyverklaring
- group: docs
  title: ''
  type: APIReference
  url: https://www.lexgo.be/developers
- group: auth
  href: https://artifacts.apis.io/lexgo-be/security/lexgo-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexgo-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lexgo.be/
created: '2026-11-15'
description: LexGO operates a specialised job board and news portal for legal, tax and compliance professionals in Belgium and Luxembourg. It provides job listings, a talent pool matching service, legal news, trainings, webinars and free legal practice tools such as calculators. The platform also hosts a directory of law firms and notaries.
image: https://cdn3.lexgo.be/lexgo_header_social.png
json_schemas:
- name: EventList
  property_count: 2
  slug: lexgo-be-event-list
- name: Event
  property_count: 10
  slug: lexgo-be-event
- name: FunctionList
  property_count: 1
  slug: lexgo-be-function-list
- name: JobDetail
  property_count: 21
  slug: lexgo-be-job-detail
- name: JobList
  property_count: 2
  slug: lexgo-be-job-list
- name: Taxonomies
  property_count: 7
  slug: lexgo-be-taxonomies
jsonld:
- class_count: 18
  name: Lexgo Be Context
  property_count: 54
  slug: lexgo-be-context
layout: provider
modified: '2026-11-15'
name: lexgo-be
nav: Providers
network: true
overview: 'lexgo-be publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Events API, Functions API, Jobs API, and 1 more. Tagged areas include Job Board, Legal News, Legal Directory, Talent Pool, and Trainings.


  The lexgo-be catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  lexgo-be''s developer surface includes API reference and 19 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 2
  name: lexgo-be Rate Limits
  slug: lexgo-be-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: lexgo-be API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: lexgo-be-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 7.0
    discoverability: 83.9
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lexgo-be/lexgo-be-2026-12-08T224518.png
security:
- kind: domain-security
  name: lexgo-be Domain Security
  slug: lexgo-be-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lexgo-be
tags:
- Job Board
- Legal News
- Legal Directory
- Talent Pool
- Trainings
- Legal Tools
website: https://www.lexgo.be/
---
