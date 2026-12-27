---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: La Suite Agentic Access
  operation_count: 58
  slug: la-suite-agentic-access
  summary_line: 58 operations · 35 acting
api_count: 2
apis:
- baseURL: https://visio-sandbox.beta.numerique.gouv.fr/external-api/v1.0
  baseurl_source: declared
  description: Application authentication and token generation
  name: La Suite Authentication API
  slug: la-suite-authentication-api
- baseURL: https://visio-sandbox.beta.numerique.gouv.fr/external-api/v1.0
  baseurl_source: declared
  description: The items API from La Suite — 30 operation(s) for items.
  name: La Suite Items API
  slug: la-suite-items-api
- baseURL: https://visio-sandbox.beta.numerique.gouv.fr/external-api/v1.0
  baseurl_source: declared
  description: The metrics API from La Suite — 1 operation(s) for metrics.
  name: La Suite Metrics API
  slug: la-suite-metrics-api
- baseURL: https://visio-sandbox.beta.numerique.gouv.fr/external-api/v1.0
  baseurl_source: declared
  description: Room management operations
  name: La Suite Rooms API
  slug: la-suite-rooms-api
- baseURL: https://visio-sandbox.beta.numerique.gouv.fr/external-api/v1.0
  baseurl_source: declared
  description: The Users API from La Suite — 5 operation(s) for users.
  name: La Suite Users API
  slug: la-suite-users-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/la-suite/capabilities/la-suite-capability-edges.yml
  title: La Suite Business Capability Map
  type: CapabilityMap
  url: capabilities/la-suite-capability-edges.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.data.gouv.fr/register?next=/dataservices
- group: docs
  title: ''
  type: APIReference
  url: https://www.data.gouv.fr/pages/spd/reference
- group: agent
  href: https://artifacts.apis.io/la-suite/agentic-access/la-suite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/la-suite-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/la-suite/rules/la-suite-rules.yml
  title: ''
  type: Spectral
  url: rules/la-suite-rules.yml
- group: design
  href: https://artifacts.apis.io/la-suite/json-ld/la-suite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/la-suite-context.jsonld
- group: design
  href: https://artifacts.apis.io/la-suite/vocabulary/la-suite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/la-suite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/la-suite/data-model/la-suite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/la-suite-data-model.yml
- group: auth
  href: https://artifacts.apis.io/la-suite/scopes/la-suite-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/la-suite-scopes.yml
- group: design
  href: https://artifacts.apis.io/la-suite/errors/la-suite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/la-suite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/la-suite/conformance/la-suite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/la-suite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/la-suite/llms/la-suite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-suite-llms.txt
- group: agent
  href: https://artifacts.apis.io/la-suite/well-known/la-suite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/la-suite-well-known.yml
- group: other
  href: https://artifacts.apis.io/la-suite/hosts/la-suite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/la-suite-hosts.yml
- group: other
  href: https://artifacts.apis.io/la-suite/vendors/la-suite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/la-suite-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lasuite.numerique.gouv.fr/legal/docs/donnees-personnelles-cookies
- group: auth
  href: https://artifacts.apis.io/la-suite/authentication/la-suite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/la-suite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/la-suite/security/la-suite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-suite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lasuite.numerique.gouv.fr/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/suitenumerique
- group: docs
  title: ''
  type: Documentation
  url: https://documentation-meet.beta.numerique.gouv.fr/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.numerique.gouv.fr/docs/406b1ea6-17fb-489b-b06c-b8e95c755306/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lasuite.numerique.gouv.fr/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://cal.com/team/rdv-lasuite/la-suite-pour-votre-organisation-publique
created: '2026-11-24'
description: La Suite numérique is the French State's sovereign, open-source collaborative workspace for public servants, built and operated by DINUM (Direction interministérielle du numérique). It bundles Docs (collaborative editing), Visio (LiveKit-based video conferencing, also published as LaSuite Meet), Fichiers (file storage, the Drive project), Tchap (Matrix messaging), Grist and Messagerie. Every product is MIT-licensed in the suitenumerique GitHub organization and self-hostable; Visio and Fichiers publish External API OpenAPI contracts.
image: https://lasuite.numerique.gouv.fr/lasuite.png
json_schemas:
- name: CreateItem
  property_count: 31
  slug: la-suite-create-item
- name: Invitation
  property_count: 8
  slug: la-suite-invitation
- name: Item
  property_count: 38
  slug: la-suite-item
- name: ListItemLight
  property_count: 33
  slug: la-suite-list-item-light
- name: ListItem
  property_count: 38
  slug: la-suite-list-item
- name: RoomCreate
  property_count: 2
  slug: la-suite-room-create
- name: Room
  property_count: 6
  slug: la-suite-room
- name: RoomUpdate
  property_count: 2
  slug: la-suite-room-update
- name: SearchItem
  property_count: 39
  slug: la-suite-search-item
- name: TokenRequest
  property_count: 4
  slug: la-suite-token-request
- name: TokenResponse
  property_count: 4
  slug: la-suite-token-response
jsonld:
- class_count: 50
  name: La Suite Context
  property_count: 87
  slug: la-suite-context
layout: provider
modified: '2026-11-24'
name: La Suite
nav: Providers
network: true
overview: 'La Suite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Items API, Metrics API, and 2 more. Tagged areas include Company, Government, France, Open Source, and Collaboration.


  The La Suite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  La Suite''s developer surface includes signup flow, API reference, authentication, documentation, support, and 19 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: La Suite API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 4
  slug: la-suite-rules
scopes:
- name: La Suite Scopes
  scope_count: 5
  slug: la-suite-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 13.3
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.37
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 60.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/la-suite/la-suite-2026-12-08T223748.png
security:
- kind: authentication
  name: La Suite Authentication
  slug: la-suite-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: La Suite Domain Security
  slug: la-suite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: la-suite
tags:
- Company
- Government
- France
- Open Source
- Collaboration
- Video Conferencing
- File Storage
- Productivity
website: https://lasuite.numerique.gouv.fr/
---
