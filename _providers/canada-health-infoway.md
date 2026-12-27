---
access_model:
  confidence: medium
  label: Free registration · gated terminology content
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - review
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Canada Health Infoway Agentic Access
  operation_count: 60
  slug: canada-health-infoway-agentic-access
  summary_line: 60 operations · 5 acting
api_count: 2
apis:
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: The CodeSystem API from Canada Health Infoway — 5 operation(s) for codesystem.
  name: Canada Health Infoway Code System API
  slug: canada-health-infoway-codesystem-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: The ConceptMap API from Canada Health Infoway — 5 operation(s) for conceptmap.
  name: Canada Health Infoway Concept Map API
  slug: canada-health-infoway-conceptmap-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: APIs for accessing map data
  name: Canada Health Infoway Maps API
  slug: canada-health-infoway-maps-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: APIs for accessing user notifications
  name: Canada Health Infoway Notification API
  slug: canada-health-infoway-notification-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: APIs for accessing package data
  name: Canada Health Infoway Packages API
  slug: canada-health-infoway-packages-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: APIs for programmatically logging in
  name: Canada Health Infoway Session API
  slug: canada-health-infoway-session-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: APIs for terminology subsets
  name: Canada Health Infoway Subsets API
  slug: canada-health-infoway-subsets-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: The ValueSet API from Canada Health Infoway — 8 operation(s) for valueset.
  name: Canada Health Infoway Value Set API
  slug: canada-health-infoway-valueset-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: The Capability Statement API from Canada Health Infoway — 1 operation(s) for capability statement.
  name: Canada Health Infoway Capability Statement API
  slug: canada-health-infoway-capability-statement-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: APIs for accessing code system data
  name: Canada Health Infoway code systems API
  slug: canada-health-infoway-code-systems-api
- baseURL: https://termapi.infoway-inforoute.ca/fhir/v1
  baseurl_source: declared
  description: APIs for accessing resource location data
  name: Canada Health Infoway Resource Locations API
  slug: canada-health-infoway-resource-locations-api
artifact_total: 21
asyncapis:
- description: ''
  name: Canada Health Infoway Notifications Webhooks
  slug: canada-health-infoway-notifications-webhooks
collections:
- collection_type: open
  name: Terminology FHIR API
  slug: open-infoway-fhir-terminology-service-api
- collection_type: open
  name: Terminology API
  slug: open-infoway-terminology-service-api
common:
- group: auth
  href: https://artifacts.apis.io/canada-health-infoway/security/canada-health-infoway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canada-health-infoway-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/canada-health-infoway/agentic-access/canada-health-infoway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/canada-health-infoway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/canada-health-infoway/authentication/canada-health-infoway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canada-health-infoway-authentication.yml
- group: design
  href: https://artifacts.apis.io/canada-health-infoway/conventions/canada-health-infoway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/canada-health-infoway-conventions.yml
- group: design
  href: https://artifacts.apis.io/canada-health-infoway/errors/canada-health-infoway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/canada-health-infoway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/canada-health-infoway/lifecycle/canada-health-infoway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/canada-health-infoway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/canada-health-infoway/conformance/canada-health-infoway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/canada-health-infoway-conformance.yml
- group: design
  href: https://artifacts.apis.io/canada-health-infoway/data-model/canada-health-infoway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/canada-health-infoway-data-model.yml
- group: agent
  href: https://artifacts.apis.io/canada-health-infoway/mcp/canada-health-infoway-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/canada-health-infoway-mcp.yml
- group: build
  href: https://artifacts.apis.io/canada-health-infoway/mcp/canada-health-infoway-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/canada-health-infoway-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/canada-health-infoway/llms/canada-health-infoway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/canada-health-infoway-llms.txt
- group: other
  href: https://artifacts.apis.io/canada-health-infoway/overlays/canada-health-infoway-fhir-terminology-service-api-overlay.yaml
  title: FHIR Terminology Service enhancements
  type: Overlay
  url: overlays/canada-health-infoway-fhir-terminology-service-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/canada-health-infoway/overlays/canada-health-infoway-terminology-service-api-overlay.yaml
  title: RESTful Terminology Service enhancements
  type: Overlay
  url: overlays/canada-health-infoway-terminology-service-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/canada-health-infoway/asyncapi/canada-health-infoway-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/canada-health-infoway-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/canada-health-infoway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ic.infoway-inforoute.ca/en/about/tou?title=8_UserReferencesAndSupports/Terms_And_License_Agreements
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infoway-inforoute.ca/en/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.infoway-inforoute.ca/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://accelero.infoway-inforoute.ca/en/tools/developer-tools
- group: docs
  title: ''
  type: Documentation
  url: https://www.infoway-inforoute.ca/en/what-we-do/connected-care/digital-health-standards
- group: docs
  title: ''
  type: APIReference
  url: https://termapi.infoway-inforoute.ca/fhir/fhir-apidocs/v1/swagger-ui
- group: start
  title: ''
  type: SignUp
  url: https://accelero.infoway-inforoute.ca/en/register
- group: start
  title: ''
  type: Login
  url: https://auth-users.infoway-inforoute.ca/auth/UI/Login
- group: company
  title: ''
  type: Blog
  url: https://www.infoway-inforoute.ca/en/blog
- group: company
  title: ''
  type: About
  url: https://www.infoway-inforoute.ca/en/about-us
- group: other
  href: https://artifacts.apis.io/canada-health-infoway/privacy/canada-health-infoway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canada-health-infoway-privacy-policy.yml
created: '2026-07-24'
description: Canada Health Infoway is an independent, federally funded not-for-profit organization that leads the adoption of digital health and pan-Canadian interoperability across Canada's province- and territory-fragmented healthcare system. Infoway stewards the pan-Canadian FHIR interoperability specifications - CA Core+ and the CA Baseline profiles developed with the Canadian Institute for Health Information (CIHI) - and operates the Canadian FHIR Registry, the Canadian URI Registry, and a national Terminology Gateway. Its developer-facing API surface, published through the Accelero developer portal, is a HAPI-FHIR R4 (4.0.1) Terminology Service exposing CodeSystem, ValueSet, and ConceptMap resources with $lookup, $expand, $translate, and $validate-code operations, alongside a companion RESTful Terminology API for browsing code systems, subsets, maps, and packages. Infoway is a standards steward and terminology infrastructure operator for the Canadian market rather than a commercial
  clinical-data platform; the terminology content APIs are gated behind free registration and a session/token login, while the FHIR CapabilityStatement is served anonymously.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Canada Health Infoway
nav: Providers
network: true
overview: 'Canada Health Infoway publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Code System API, Concept Map API, Maps API, and 8 more. Tagged areas include Healthcare, Canada, FHIR, HL7, and Interoperability.


  The Canada Health Infoway catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Canada Health Infoway''s developer surface includes authentication, documentation, API reference, signup flow, engineering blog, and 21 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Canada Health Infoway API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: canada-health-infoway-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.99
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 50.2
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 36.4
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/canada-health-infoway/canada-health-infoway-2026-07-25T204326.png
security:
- kind: authentication
  name: Canada Health Infoway Authentication
  slug: canada-health-infoway-authentication
  summary_line: apiKey/http/session · 3 schemes
- kind: domain-security
  name: Canada Health Infoway Domain Security
  slug: canada-health-infoway-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse and download Canadian terminology content (RESTful API)
  slug: canada-health-infoway-browse-and-download-terminology
  url: https://artifacts.apis.io/canada-health-infoway/skills/canada-health-infoway-browse-and-download-terminology.md
- name: Translate a code between code systems (FHIR $translate)
  slug: canada-health-infoway-translate-concept
  url: https://artifacts.apis.io/canada-health-infoway/skills/canada-health-infoway-translate-concept.md
- name: Validate and look up a clinical code (FHIR terminology)
  slug: canada-health-infoway-validate-and-lookup-code
  url: https://artifacts.apis.io/canada-health-infoway/skills/canada-health-infoway-validate-and-lookup-code.md
slug: canada-health-infoway
tags:
- Healthcare
- Canada
- FHIR
- HL7
- Interoperability
- Terminology
- National Health System
- Digital Health
- Standards
- CA Core
website: https://www.infoway-inforoute.ca/en/
---
