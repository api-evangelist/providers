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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Taktovka Agentic Access
  operation_count: 13
  slug: taktovka-com-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.taktovka.com/v1
  baseurl_source: declared
  description: Absences and leave balances
  name: Taktovka Absences API
  slug: taktovka-com-absences-api
- baseURL: https://api.taktovka.com/v1
  baseurl_source: declared
  description: Clocked time and hours of a month
  name: Taktovka Attendance API
  slug: taktovka-com-attendance-api
- baseURL: https://api.taktovka.com/v1
  baseurl_source: declared
  description: Locations and positions
  name: Taktovka Company API
  slug: taktovka-com-company-api
- baseURL: https://api.taktovka.com/v1
  baseurl_source: declared
  description: The API itself and the key
  name: Taktovka Meta API
  slug: taktovka-com-meta-api
- baseURL: https://api.taktovka.com/v1
  baseurl_source: declared
  description: The roster
  name: Taktovka People API
  slug: taktovka-com-people-api
- baseURL: https://api.taktovka.com/v1
  baseurl_source: declared
  description: 'The published roster: weeks, versions, shifts'
  name: Taktovka Schedules API
  slug: taktovka-com-schedules-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/taktovka-com/capabilities/taktovka-com-capability-edges.yml
  title: Taktovka Business Capability Map
  type: CapabilityMap
  url: capabilities/taktovka-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taktovka-com/agentic-access/taktovka-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taktovka-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/taktovka-com/rules/taktovka-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taktovka-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taktovka-com/json-ld/taktovka-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taktovka-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taktovka-com/vocabulary/taktovka-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taktovka-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taktovka-com/data-model/taktovka-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taktovka-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://taktovka.com/bezpecnost#nahlasenie
- group: design
  href: https://artifacts.apis.io/taktovka-com/errors/taktovka-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taktovka-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taktovka-com/conformance/taktovka-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taktovka-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taktovka-com/llms/taktovka-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taktovka-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/taktovka-com/well-known/taktovka-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taktovka-com-security.txt
- group: agent
  href: https://artifacts.apis.io/taktovka-com/well-known/taktovka-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taktovka-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taktovka-com/hosts/taktovka-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taktovka-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/taktovka-com/vendors/taktovka-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taktovka-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taktovka.com/
- group: start
  title: ''
  type: Login
  url: https://taktovka.com/login
- group: auth
  href: https://artifacts.apis.io/taktovka-com/authentication/taktovka-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taktovka-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taktovka-com/security/taktovka-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taktovka-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taktovka-com/security/taktovka-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taktovka-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taktovka.com/
created: '2026-11-26'
description: Taktovka provides a cloud‑based workforce scheduling and attendance platform for hospitality businesses in Slovakia and the Czech Republic. It offers shift planning, time‑tracking, payroll calculations and compliance tools for restaurants, cafés, hotels and small enterprises.
image: https://taktovka.com/og-sk.png
json_schemas:
- name: Employee
  property_count: 12
  slug: taktovka-com-employee
- name: Hours
  property_count: 8
  slug: taktovka-com-hours
- name: Location
  property_count: 7
  slug: taktovka-com-location
- name: Me
  property_count: 3
  slug: taktovka-com-me
- name: Shift
  property_count: 16
  slug: taktovka-com-shift
- name: TimeEntry
  property_count: 11
  slug: taktovka-com-time-entry
jsonld:
- class_count: 13
  name: Taktovka Com Context
  property_count: 73
  slug: taktovka-com-context
layout: provider
modified: '2026-11-26'
name: Taktovka
nav: Providers
network: true
overview: 'Taktovka publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Absences API, Attendance API, Company API, and 3 more. Tagged areas include Company.


  The Taktovka catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taktovka''s developer surface includes authentication and 19 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Taktovka API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: taktovka-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Taktovka Authentication
  slug: taktovka-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Taktovka Domain Security
  slug: taktovka-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Taktovka Vulnerability Disclosure
  slug: taktovka-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taktovka-com
tags:
- Company
website: https://taktovka.com/
---
