---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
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
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OpenTravel Alliance Agentic Access
  operation_count: 9
  slug: opentravel-alliance-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 8
apis:
- baseURL: http://127.0.0.1/
  baseurl_source: spec
  description: The Facilities API from OpenTravel Alliance — 2 operation(s) for facilities.
  name: OpenTravel Alliance Facilities API
  phrasing_intents:
  - id: HospitalityFacilitySearch
    intent: Search hotel and conference facilities
    question: Which hotels and conference facilities match my search criteria?
  - id: Get
    intent: Get a facility by identifier
    question: How do I look up one facility by its identifier?
  phrasing_ops: 2
  slug: opentravel-alliance-facilities-api
- baseURL: http://127.0.0.1/
  baseurl_source: spec
  description: The HospitalityFindHospitalityAvailability API from OpenTravel Alliance — 1 operation(s) for hospitalityfindhospitalityavailability.
  name: OpenTravel Alliance Hospitality Find Hospitality Availability API
  phrasing_intents:
  - id: FindHospitalityAvailability
    intent: Find hotel room availability
    question: What rooms are available at a hotel for my dates?
  phrasing_ops: 1
  slug: opentravel-alliance-hospitalityfindhospitalityavailability-api
- baseURL: http://127.0.0.1/
  baseurl_source: spec
  description: The HospitalityOffers API from OpenTravel Alliance — 1 operation(s) for hospitalityoffers.
  name: OpenTravel Alliance Hospitality Offers API
  phrasing_intents:
  - id: FindMultiPropertyOffers
    intent: Find hotel offers across properties
    question: How do I find hotel offers across several properties at once?
  phrasing_ops: 1
  slug: opentravel-alliance-hospitalityoffers-api
- baseURL: http://127.0.0.1/
  baseurl_source: spec
  description: The HospitalityPropertyOffers API from OpenTravel Alliance — 1 operation(s) for hospitalitypropertyoffers.
  name: OpenTravel Alliance Hospitality Property Offers API
  phrasing_intents:
  - id: FindSinglePropertyOffers
    intent: Find offers for a hotel property
    question: What room offers are available for a hotel property?
  phrasing_ops: 1
  slug: opentravel-alliance-hospitalitypropertyoffers-api
- baseURL: http://127.0.0.1/
  baseurl_source: spec
  description: The HospitalityRetrieveFacilityAvailability API from OpenTravel Alliance — 1 operation(s) for hospitalityretrievefacilityavailability.
  name: OpenTravel Alliance Hospitality Retrieve Facility Availability API
  phrasing_intents:
  - id: RetrieveHospitalityAvailability
    intent: Check hotel facility availability
    question: Is the hotel facility available for my dates?
  phrasing_ops: 1
  slug: opentravel-alliance-hospitalityretrievefacilityavailability-api
- baseURL: http://127.0.0.1/v1_0
  baseurl_source: spec
  description: The HotelDescriptiveContents API from OpenTravel Alliance — 3 operation(s) for hoteldescriptivecontents.
  name: OpenTravel Alliance Hotel Descriptive Contents API
  phrasing_intents:
  - id: Get
    intent: Get hotel descriptive content
    question: Can I get descriptive content for a single hotel by hotel code?
  - id: Notification
    intent: Send a hotel descriptive content notification
    question: How do I send a descriptive content notification for a hotel?
  - id: Query
    intent: Query hotel descriptive content
    question: Can I query hotel descriptive content with a request body?
  phrasing_ops: 3
  slug: opentravel-alliance-hoteldescriptivecontents-api
artifact_total: 42
asyncapis:
- description: ''
  name: Opentravel Alliance Notifications Webhooks
  slug: opentravel-alliance-notifications-webhooks
collections:
- collection_type: open
  name: FacilityResource
  slug: open-opentravel-2018a-facility-resource-defs
- collection_type: open
  name: FacilityResource
  slug: open-opentravel-2018a-facility-resource
- collection_type: open
  name: HospitalityOffersResource
  slug: open-opentravel-2018a-hospitality-offers-resource-defs
- collection_type: open
  name: HospitalityOffersResource
  slug: open-opentravel-2018a-hospitality-offers-resource
- collection_type: open
  name: FacilityResource
  slug: open-opentravel-2020a-facility-resource-defs
- collection_type: open
  name: FacilityResource
  slug: open-opentravel-2020a-facility-resource
- collection_type: open
  name: HotelDescriptiveContentResource
  slug: open-opentravel-2020a-hotel-descriptive-content-resource-defs
- collection_type: open
  name: HotelDescriptiveContentResource
  slug: open-opentravel-2020a-hotel-descriptive-content-resource
common:
- group: other
  href: https://artifacts.apis.io/opentravel-alliance/capabilities/opentravel-alliance-capability-edges.yml
  title: OpenTravel Alliance Business Capability Map
  type: CapabilityMap
  url: capabilities/opentravel-alliance-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OpenTravel/OpenTravel-Specifications/issues
- group: other
  href: https://artifacts.apis.io/opentravel-alliance/overlays/opentravel-alliance-2020a-hotel-descriptive-content-resource-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opentravel-alliance-2020a-hotel-descriptive-content-resource-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-hotel-descriptive-content.md
  title: ''
  type: AgentSkill
  url: skills/opentravel-alliance-hotel-descriptive-content.md
- group: other
  href: https://artifacts.apis.io/opentravel-alliance/overlays/opentravel-alliance-2020a-facility-resource-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opentravel-alliance-2020a-facility-resource-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-facility-resource.md
  title: ''
  type: AgentSkill
  url: skills/opentravel-alliance-facility-resource.md
- group: other
  href: https://artifacts.apis.io/opentravel-alliance/overlays/opentravel-alliance-2018a-hospitality-offers-resource-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opentravel-alliance-2018a-hospitality-offers-resource-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-hospitality-offers.md
  title: ''
  type: AgentSkill
  url: skills/opentravel-alliance-hospitality-offers.md
- group: other
  href: https://artifacts.apis.io/opentravel-alliance/overlays/opentravel-alliance-2018a-facility-resource-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/opentravel-alliance-2018a-facility-resource-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-hospitality-facility-availability.md
  title: ''
  type: AgentSkill
  url: skills/opentravel-alliance-hospitality-facility-availability.md
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/agentic-access/opentravel-alliance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentravel-alliance-agentic-access.yml
- group: start
  title: OpenTravel Developers Network (ODN) — free self-serve portal for all implementers
  type: DeveloperPortal
  url: https://www.opentraveldevelopersnetwork.com/
- group: start
  title: Download OTM Tool — DEx overview, walkthrough videos and install instructions
  type: GettingStarted
  url: https://opentravel.org/download-otm-tool/
- group: operate
  title: Specification Assistance — question and comment form by travel domain
  type: Support
  url: https://opentravel.org/spec-assistance/
- group: operate
  title: ODN Implementer Support
  type: HelpCenter
  url: https://www.opentraveldevelopersnetwork.com/schema-support
- group: operate
  title: ODN Current Work — active workgroup and publication activity
  type: Roadmap
  url: https://www.opentraveldevelopersnetwork.com/all-active-work-public
- group: start
  title: ODN member log in (free registration at /user/register)
  type: Login
  url: https://www.opentraveldevelopersnetwork.com/user
- group: other
  title: ODN Schema Products — publications and publication artifacts
  type: Download
  url: https://www.opentraveldevelopersnetwork.com/schema-products-page
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/mcp/opentravel-alliance-mcp.yml
  title: OAuth 2.1 protected MCP server at https://opentravel.org/wp-json/mcp/mcp-oauth-server
  type: MCPServer
  url: mcp/opentravel-alliance-mcp.yml
- group: build
  href: https://artifacts.apis.io/opentravel-alliance/mcp/opentravel-alliance-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/opentravel-alliance-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/well-known/opentravel-alliance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opentravel-alliance-well-known.yml
- group: auth
  href: https://artifacts.apis.io/opentravel-alliance/authentication/opentravel-alliance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opentravel-alliance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opentravel-alliance/scopes/opentravel-alliance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/opentravel-alliance-scopes.yml
- group: build
  href: https://artifacts.apis.io/opentravel-alliance/packages/opentravel-alliance-packages.yml
  title: ''
  type: Packages
  url: packages/opentravel-alliance-packages.yml
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/llms/opentravel-alliance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opentravel-alliance-llms.txt
- group: design
  href: https://artifacts.apis.io/opentravel-alliance/conformance/opentravel-alliance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentravel-alliance-conformance.yml
- group: design
  href: https://artifacts.apis.io/opentravel-alliance/errors/opentravel-alliance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opentravel-alliance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opentravel-alliance/lifecycle/opentravel-alliance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opentravel-alliance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opentravel-alliance/conventions/opentravel-alliance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opentravel-alliance-conventions.yml
- group: operate
  href: https://artifacts.apis.io/opentravel-alliance/changelog/opentravel-alliance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opentravel-alliance-changelog.yml
- group: design
  href: https://artifacts.apis.io/opentravel-alliance/data-model/opentravel-alliance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opentravel-alliance-data-model.yml
- group: design
  href: https://artifacts.apis.io/opentravel-alliance/asyncapi/opentravel-alliance-notifications-webhooks.yml
  title: OTM notification operation catalog (no AsyncAPI is published)
  type: Webhooks
  url: asyncapi/opentravel-alliance-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/opentravel-alliance/skills/_index.yml
  title: Four packaged agent skills grounded in the published OTM resource contracts
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/opentravel-alliance/security/opentravel-alliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentravel-alliance-domain-security.yml
- group: design
  href: https://artifacts.apis.io/opentravel-alliance/vocabulary/opentravel-alliance-vocabulary.yml
  title: OpenTravel Code Lists — 193 code lists / 4,052 enumerated terms across three OTM CodeList libraries
  type: Vocabulary
  url: vocabulary/opentravel-alliance-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/opentravel-alliance/cli/opentravel-alliance-cli.yml
  title: ota2compile — the OTA2 Type Library Compiler command line (schema-compiler-cli)
  type: CLI
  url: cli/opentravel-alliance-cli.yml
- group: build
  href: https://artifacts.apis.io/opentravel-alliance/examples/_index.yml
  title: OpenTravel-published JSON example payloads bound 1:1 to the 2018A resource operations
  type: Examples
  url: examples/_index.yml
- group: docs
  href: https://artifacts.apis.io/opentravel-alliance/json-schema/opentravel-2020a-codelist-4-0-0.schema.json
  title: CodeList 4.0.0 (2020A) — 108 code lists, 2,341 terms (JSON Schema draft-04)
  type: JSONSchema
  url: json-schema/opentravel-2020a-codelist-4-0-0.schema.json
- group: docs
  href: https://artifacts.apis.io/opentravel-alliance/json-schema/opentravel-2020a-codelist-4-1-0.schema.json
  title: CodeList 4.1.0 (2020A) — DeadlineDropTime_Enum_Copy extension library
  type: JSONSchema
  url: json-schema/opentravel-2020a-codelist-4-1-0.schema.json
- group: docs
  href: https://artifacts.apis.io/opentravel-alliance/json-schema/opentravel-2018a-codelist-3-0-0.schema.json
  title: CodeList 3.0.0 (2018A) — 84 code lists, 1,705 terms (JSON Schema draft-04)
  type: JSONSchema
  url: json-schema/opentravel-2018a-codelist-3-0-0.schema.json
- group: docs
  title: OTM-generated model and resource reference for the 2018A Object Suite (619 HTML pages, compiler -H/--compileHTML output). The only generated reference in the public mirror.
  type: APIReference
  url: https://github.com/OpenTravel/OpenTravel-Specifications/tree/master/OTA2.0/OTA2.0_2018A_ObjectSuite/OpenTravel_2018A_ObjectSuite_Resources/documentation
- group: company
  title: ''
  type: Website
  url: https://opentravel.org/
- group: company
  title: ''
  type: About
  url: https://opentravel.org/about-us/
- group: docs
  title: OpenTravel Specifications
  type: Specifications
  url: https://opentravel.org/specifications/
- group: docs
  title: About the OpenTravel 2.0 Object Model
  type: Documentation
  url: https://opentravel.org/about-2-0-object-model/
- group: other
  title: Download the OpenTravel Specification (lead-capture form, terms acceptance required)
  type: Download
  url: https://opentravel.org/download-the-opentravel-specification/
- group: other
  title: Download the OpenTravel Code List
  type: Download
  url: https://opentravel.org/download-code-list/
- group: other
  title: Download the OTM Development Environment (DEx)
  type: Download
  url: https://opentravel.org/download-otm-tool/
- group: other
  title: OpenTravel-Specifications public GitHub mirror
  type: Repository
  url: https://github.com/OpenTravel/OpenTravel-Specifications
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenTravel
- group: start
  title: OTM Library Repository console (login required)
  type: Registry
  url: https://opentravelmodel.net/
- group: other
  title: OpenTravel Message Adopters and Integrators
  type: Directory
  url: https://opentravel.org/opentravel-message-adopters-integrators/
- group: commercial
  title: Membership dues by revenue band
  type: Pricing
  url: https://opentravel.org/membership/
- group: start
  title: ''
  type: SignUp
  url: https://opentravel.org/join-opentravel/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opentravel.org/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opentravel.org/privacy-policy/
- group: commercial
  title: OpenTravel Intellectual Property Policy
  type: License
  url: https://opentravel.org/intellectual-property/
- group: other
  title: ''
  type: Governance
  url: https://opentravel.org/governance/
- group: company
  title: ''
  type: Partners
  url: https://opentravel.org/partners/
- group: company
  title: ''
  type: Blog
  url: https://opentravel.org/announcements/
- group: operate
  title: ''
  type: Contact
  url: https://opentravel.org/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://opentravel.org/frequently-asked-questions/
created: '2026-07-28'
description: 'The OpenTravel Alliance is a volunteer, non-profit travel technology standards body headquartered in Melbourne, Florida, United States. Since 1999 it has published the OpenTravel Specification — the OTA 1.0 XML message suite (releases 2001A through 2024A) and the model-driven OpenTravel 2.0 Object Model (OTM), which generates XML Schema, JSON Schema and Swagger 2.0 resource contracts — plus the OpenTravel Code Lists used across air, hospitality, car rental, cruise, rail, GDS, channel and technology-provider systems. OpenTravel does not operate a booking service or sit in the distribution chain itself; it supplies the message vocabulary that suppliers, GDSs, channel managers and OTAs implement between each other, which makes it a switching-cost reducer rather than a switching-cost holder. Its API posture is honest but thin: there is no OpenTravel-operated runtime API and no public certification registry, though it does run a free self-serve developer portal — the OpenTravel
  Developers Network at opentraveldevelopersnetwork.com — and, as of 2026, an OAuth 2.1 protected Model Context Protocol server on opentravel.org. Specifications are royalty-free and free of charge, but the canonical download is behind a name/company/email lead-capture form with terms acceptance, and the OTM repository and member review periods are membership-gated ($950–$11,250/yr by revenue band). A public, unlicensed GitHub mirror at github.com/OpenTravel/OpenTravel-Specifications carries the bulk of the corpus — including eight Swagger 2.0 resource contracts — and is the only ungated route to machine-readable artifacts. The organization has announced work with the Linux Foundation to form an Open Travel Foundation.'
examples:
- key_count: 1
  name: Opentravel 2018A Hospitality Facility Facilityqueryfacilitysearch
  slug: opentravel-2018a-hospitality-facility-facilityqueryfacilitysearch
- key_count: 1
  name: Opentravel 2018A Hospitality Facility Facilityqueryfindhospitalityavailability
  slug: opentravel-2018a-hospitality-facility-facilityqueryfindhospitalityavailability
- key_count: 1
  name: Opentravel 2018A Hospitality Facility Facilityqueryretrievehospitalityavailability
  slug: opentravel-2018a-hospitality-facility-facilityqueryretrievehospitalityavailability
- key_count: 1
  name: Opentravel 2018A Hospitality Facility Hospitalityfacilities
  slug: opentravel-2018a-hospitality-facility-hospitalityfacilities
- key_count: 1
  name: Opentravel 2018A Hospitality Offers Hospitalityoffersqueryfindhospitalityoffers
  slug: opentravel-2018a-hospitality-offers-hospitalityoffersqueryfindhospitalityoffers
- key_count: 1
  name: Opentravel 2018A Hospitality Offers Multipropertyhospitalityoffers
  slug: opentravel-2018a-hospitality-offers-multipropertyhospitalityoffers
- key_count: 1
  name: Opentravel 2018A Hospitality Offers Singlepropertyhospitalityoffers
  slug: opentravel-2018a-hospitality-offers-singlepropertyhospitalityoffers
image: https://opentravel.org/wp-content/uploads/2025/08/opentravel-favicon2.png
json_schemas:
- name: CodeList
  property_count: 0
  slug: opentravel-2018a-codelist-3-0-0.schema
- name: HospitalityFacility
  property_count: 0
  slug: opentravel-2018a-hospitality-facility-trim.schema
- name: HospitalityOffers
  property_count: 0
  slug: opentravel-2018a-hospitality-offers-trim.schema
- name: CodeList
  property_count: 0
  slug: opentravel-2020a-codelist-4-0-0.schema
- name: CodeList
  property_count: 0
  slug: opentravel-2020a-codelist-4-1-0.schema
- name: Common
  property_count: 0
  slug: opentravel-2020a-common-5-0-0-trim.schema
- name: FacilityResource
  property_count: 0
  slug: opentravel-2020a-facility-resource-trim.schema
- name: HospitalityContent
  property_count: 0
  slug: opentravel-2020a-hospitality-content-hospitality-resources-trim.schema
- name: Organization
  property_count: 0
  slug: opentravel-2020a-organization-4-1-0-trim.schema
- name: OrganizationHospitality
  property_count: 0
  slug: opentravel-2020a-organization-hospitality-4-0-0-trim.schema
layout: provider
mcp_servers:
- description: Remote MCP server at opentravel.org.
  name: OAuth 2.1 protected MCP server at https://opentravel.org/wp-json/mcp/mcp-oauth-server
  slug: oauth-2-1-protected-mcp-server-at-https-opentravel-org-wp-json-mcp-mcp-oauth-server
modified: '2026-07-28'
name: OpenTravel Alliance
nav: Providers
network: true
overview: 'OpenTravel Alliance publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Facilities API, Hospitality Find Hospitality Availability API, Hospitality Offers API, and 3 more. Tagged areas include Travel, United States, Standards, Aviation, and Hospitality.


  The OpenTravel Alliance catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OpenTravel Alliance''s developer surface includes getting-started guide, support, authentication, changelog, CLI, code examples, API reference, and 55 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: OpenTravel Alliance API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: opentravel-alliance-rules
scopes:
- name: OpenTravel Alliance Scopes
  scope_count: 1
  slug: opentravel-alliance-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.6
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.5
    catalog_earned_first_party: 5.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 33.3
    contract_quality: 53.6
    developer_ergonomics: 43.6
    discoverability: 71.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opentravel-alliance/opentravel-alliance-2026-08-07T190651.png
security:
- kind: authentication
  name: OpenTravel Alliance Authentication
  slug: opentravel-alliance-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: OpenTravel Alliance Domain Security
  slug: opentravel-alliance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: OpenTravel 2020A facility resource
  slug: opentravel-alliance-facility-resource
  url: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-facility-resource.md
- name: OpenTravel 2018A hospitality facility availability
  slug: opentravel-alliance-hospitality-facility-availability
  url: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-hospitality-facility-availability.md
- name: OpenTravel 2018A hospitality offers
  slug: opentravel-alliance-hospitality-offers
  url: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-hospitality-offers.md
- name: OpenTravel 2020A hotel descriptive content
  slug: opentravel-alliance-hotel-descriptive-content
  url: https://artifacts.apis.io/opentravel-alliance/skills/opentravel-alliance-hotel-descriptive-content.md
slug: opentravel-alliance
tags:
- Travel
- United States
- Standards
- Aviation
- Hospitality
- Hotels
- Car Rental
- Rail
- Cruise
- Distribution
- GDS
- Booking
- Channels
- XML
- JSON Schema
website: https://opentravel.org/
---
