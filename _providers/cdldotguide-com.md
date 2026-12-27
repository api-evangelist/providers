---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CDL Waypoint Agentic Access
  operation_count: 6
  slug: cdldotguide-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://cdldotguide.com/api/v1
  baseurl_source: declared
  description: The Index.json API from CDL Waypoint, for index.json.
  name: CDL Waypoint Index.json API
  slug: cdldotguide-com-index-json-api
- baseURL: https://cdldotguide.com/api/v1
  baseurl_source: declared
  description: The States API from CDL Waypoint, for states.
  name: CDL Waypoint States API
  slug: cdldotguide-com-states-api
- baseURL: https://cdldotguide.com/api/v1
  baseurl_source: declared
  description: The States.json API from CDL Waypoint, for states.json.
  name: CDL Waypoint States.json API
  slug: cdldotguide-com-states-json-api
- baseURL: https://cdldotguide.com/api/v1
  baseurl_source: declared
  description: The Tools.json API from CDL Waypoint, for tools.json.
  name: CDL Waypoint Tools.json API
  slug: cdldotguide-com-tools-json-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/cdldotguide-com/json-ld/cdldotguide-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cdldotguide-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cdldotguide-com/vocabulary/cdldotguide-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cdldotguide-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cdldotguide-com/data-model/cdldotguide-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cdldotguide-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cdldotguide-com/agentic-access/cdldotguide-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cdldotguide-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cdldotguide-com/rules/cdldotguide-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cdldotguide-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cdldotguide-com/errors/cdldotguide-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cdldotguide-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cdldotguide-com/conformance/cdldotguide-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cdldotguide-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cdldotguide-com/llms/cdldotguide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cdldotguide-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cdldotguide-com/well-known/cdldotguide-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cdldotguide-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cdldotguide-com/hosts/cdldotguide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cdldotguide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cdldotguide-com/vendors/cdldotguide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cdldotguide-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cdldotguide-com/security/cdldotguide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cdldotguide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cdldotguide.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cdldotguide.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://cdldotguide.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdldotguide.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdldotguide.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://cdldotguide.com/contact
created: '2026-11-29'
description: CDL Waypoint provides a comprehensive data API for Commercial Driver's License (CDL) information, including school locations, physical examination clinics, and cost details across all U.S. states. Users can query the platform to find nearby CDL schools, locate DOT‑approved physical exam providers, and compare associated fees, supporting both prospective drivers and industry stakeholders in navigating licensing requirements efficiently. The service aggregates state‑by‑state data, offering searchable maps and detailed listings to streamline the CDL acquisition process.
image: https://cdldotguide.com/assets/photos/interstate-truck-1600.webp
json_schemas:
- name: ClinicList
  property_count: 0
  slug: cdldotguide-com-clinic-list
- name: Index
  property_count: 0
  slug: cdldotguide-com-index
- name: SchoolList
  property_count: 0
  slug: cdldotguide-com-school-list
- name: StateList
  property_count: 0
  slug: cdldotguide-com-state-list
- name: State
  property_count: 0
  slug: cdldotguide-com-state
- name: ToolList
  property_count: 0
  slug: cdldotguide-com-tool-list
jsonld:
- class_count: 14
  name: Cdldotguide Com Context
  property_count: 71
  slug: cdldotguide-com-context
layout: provider
modified: '2026-11-29'
name: CDL Waypoint
nav: Providers
network: true
overview: 'CDL Waypoint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Index.json API, States API, States.json API, and 1 more. Tagged areas include Transportation, Licensing, Education, Data API, and United States.


  The CDL Waypoint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CDL Waypoint''s developer surface includes documentation, API reference, and 16 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: CDL Waypoint API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: cdldotguide-com-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 37.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: CDL Waypoint Domain Security
  slug: cdldotguide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cdldotguide-com
tags:
- Transportation
- Licensing
- Education
- Data API
- United States
website: https://cdldotguide.com/
---
