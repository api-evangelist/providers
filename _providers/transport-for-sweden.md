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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Trafiklab is an open platform for innovation in Swedish public transport, providing both static and real‑time public transport data. Initiated in 2011 as a collaboration between Samtrafiken, SL and RI
  name: Transport for Sweden
  slug: transport-for-sweden
- description: Transport for Sweden API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Transport for Sweden API
  slug: transport-for-sweden-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/transport-for-sweden/rules/transport-for-sweden-rules.yml
  title: ''
  type: Spectral
  url: rules/transport-for-sweden-rules.yml
- group: design
  href: https://artifacts.apis.io/transport-for-sweden/json-ld/transport-for-sweden-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transport-for-sweden-context.jsonld
- group: design
  href: https://artifacts.apis.io/transport-for-sweden/vocabulary/transport-for-sweden-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transport-for-sweden-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transport-for-sweden/data-model/transport-for-sweden-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transport-for-sweden-data-model.yml
- group: auth
  href: https://artifacts.apis.io/transport-for-sweden/authentication/transport-for-sweden-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transport-for-sweden-authentication.yml
- group: design
  href: https://artifacts.apis.io/transport-for-sweden/conformance/transport-for-sweden-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transport-for-sweden-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transport-for-sweden/llms/transport-for-sweden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transport-for-sweden-llms.txt
- group: other
  href: https://artifacts.apis.io/transport-for-sweden/hosts/transport-for-sweden-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transport-for-sweden-hosts.yml
- group: other
  href: https://artifacts.apis.io/transport-for-sweden/vendors/transport-for-sweden-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transport-for-sweden-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.trafiklab.se
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.trafiklab.se/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trafiklab.se/docs/getting-started/using-trafiklab
- group: docs
  title: ''
  type: Documentation
  url: https://developer.trafiklab.se/
- group: auth
  href: https://artifacts.apis.io/transport-for-sweden/security/transport-for-sweden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transport-for-sweden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trafiklab.se/api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-23'
  detail: Documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.koda.trafiklab.se/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Trafiklab is an open platform for innovation in Swedish public transport, providing both static and real‑time public transport data. Initiated in 2011 as a collaboration between Samtrafiken, SL and RISE Viktoria, it helps Swedish transport companies meet EU ITS Directive requirements and offers APIs for developers to build mobility solutions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transport-for-sweden.png
json_schemas:
- name: PostActionRequest
  property_count: 19
  slug: transport-for-sweden-post-action-request
- name: PostActionResponse
  property_count: 22
  slug: transport-for-sweden-post-action-response
jsonld:
- class_count: 2
  name: Transport For Sweden Context
  property_count: 27
  slug: transport-for-sweden-context
layout: provider
modified: '2026-05-28'
name: Transport for Sweden
nav: Providers
network: true
overview: 'Transport for Sweden is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Public APIs, Open Data, Mobility, and Sweden.


  The Transport for Sweden catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Transport for Sweden''s developer surface includes authentication, support, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Transport for Sweden API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: transport-for-sweden-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 13.3
      score: 11.3
      weight: 0.15
    base: 24.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.8
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 4.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transport-for-sweden/transport-for-sweden-2026-06-20T195617.png
security:
- kind: authentication
  name: Transport for Sweden Authentication
  slug: transport-for-sweden-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Transport for Sweden Domain Security
  slug: transport-for-sweden-domain-security
  summary_line: TLSv1.3
slug: transport-for-sweden
tags:
- Transportation
- Public APIs
- Open Data
- Mobility
- Sweden
website: https://www.trafiklab.se/api
---
