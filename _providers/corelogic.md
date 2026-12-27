---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: CoreLogic (Cotality) Agentic Access
  operation_count: 43
  slug: corelogic-agentic-access
  summary_line: 43 operations · 11 acting
api_count: 2
apis:
- description: Trestle's RETS endpoint implements the RETS 1.8 specification on top of the same data catalog as the RESO Web API. The service is session-less; authentication uses HTTP Basic with client credentials o
  name: Trestle RETS
  slug: trestle-rets
- description: 'The Direct Web API MLO reference exposes Member Loan Officer / lender-side data from the Matrix MLS platform via OData. Used to integrate originator and loan-officer profiles, branches, and licensing '
  name: Direct Web API — MLO
  slug: direct-webapi-mlo
- description: The Participant Reporting API allows MLS staff and brokerages to report broker/agent participation events back to Trestle. Documented in a published PDF reference; used for audit, compliance, and roya
  name: Participant Reporting API
  slug: participant-reporting-api
- description: 360 Property Data is Cotality's enterprise property data product covering structure, ownership, tax, mortgages, hazard risk, climate risk, and geospatial overlays across approximately 99% of U.S. resi
  name: 360 Property Data
  slug: 360-property-data
- description: 'Climate Risk Analytics (CRA) delivers parcel- and structure-level chronic climate risk indices and acute peril scores across the continental United States and the District of Columbia. Chronic Perils '
  name: Climate Risk Analytics
  slug: climate-risk-analytics
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: CRM contact records (name, address, phone, email).
  name: CoreLogic (Cotality) Contacts API
  slug: corelogic-contacts-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Aggregated dashboard data for the agent home screen.
  name: CoreLogic (Cotality) DashboardAPI API
  slug: corelogic-dashboardapi-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Service-level metadata and available resources.
  name: CoreLogic (Cotality) DataSystem API
  slug: corelogic-datasystem-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Outbound messages sent to contacts.
  name: CoreLogic (Cotality) EmailHistory API
  slug: corelogic-emailhistory-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Metadata describing fields available on each resource.
  name: CoreLogic (Cotality) Field API
  slug: corelogic-field-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Transactional change history for tracked resources.
  name: CoreLogic (Cotality) HistoryTransactional API
  slug: corelogic-historytransactional-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Property lists / carts attached to contacts.
  name: CoreLogic (Cotality) Lists API
  slug: corelogic-lists-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Enumerated lookup values used across resources.
  name: CoreLogic (Cotality) Lookup API
  slug: corelogic-lookup-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Listing media (photos, videos, documents).
  name: CoreLogic (Cotality) Media API
  slug: corelogic-media-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: MLS member (agent) records.
  name: CoreLogic (Cotality) Member API
  slug: corelogic-member-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Resource model definitions.
  name: CoreLogic (Cotality) Model API
  slug: corelogic-model-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: MLS office (brokerage) records.
  name: CoreLogic (Cotality) Office API
  slug: corelogic-office-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Scheduled open-house events.
  name: CoreLogic (Cotality) OpenHouse API
  slug: corelogic-openhouse-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Contact-scoped listing notes, views, and preferences.
  name: CoreLogic (Cotality) PortalContents API
  slug: corelogic-portalcontents-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: MLS property listings and detail records.
  name: CoreLogic (Cotality) Property API
  slug: corelogic-property-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Per-room detail for listed properties.
  name: CoreLogic (Cotality) PropertyRooms API
  slug: corelogic-propertyrooms-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Per-unit detail for multi-unit properties.
  name: CoreLogic (Cotality) PropertyUnitTypes API
  slug: corelogic-propertyunittypes-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: MLS team records.
  name: CoreLogic (Cotality) Teams API
  slug: corelogic-teams-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Per-user preference key/value store.
  name: CoreLogic (Cotality) UserRegistry API
  slug: corelogic-userregistry-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: MLS-specific extensions to the RESO Property resource.
  name: CoreLogic (Cotality) Custom Property API
  slug: corelogic-custom-property-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Saved listing search criteria with auto-email schedules.
  name: CoreLogic (Cotality) Saved Searches API
  slug: corelogic-saved-searches-api
- baseURL: https://api.cotality.com/trestle/odata
  baseurl_source: declared
  description: Membership relationships between teams and members.
  name: CoreLogic (Cotality) Team Members API
  slug: corelogic-team-members-api
artifact_total: 86
collections:
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts API
  slug: open-corelogic-contacts-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts CustomProperty API
  slug: open-corelogic-customproperty-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts DashboardAPI API
  slug: open-corelogic-dashboardapi-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts DataSystem API
  slug: open-corelogic-datasystem-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM
  slug: open-corelogic-direct-webapi-crm
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts EmailHistory API
  slug: open-corelogic-emailhistory-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Field API
  slug: open-corelogic-field-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts HistoryTransactional API
  slug: open-corelogic-historytransactional-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Lists API
  slug: open-corelogic-lists-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Lookup API
  slug: open-corelogic-lookup-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Media API
  slug: open-corelogic-media-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Member API
  slug: open-corelogic-member-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Model API
  slug: open-corelogic-model-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Office API
  slug: open-corelogic-office-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts OpenHouse API
  slug: open-corelogic-openhouse-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts PortalContents API
  slug: open-corelogic-portalcontents-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Property API
  slug: open-corelogic-property-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts PropertyRooms API
  slug: open-corelogic-propertyrooms-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts PropertyUnitTypes API
  slug: open-corelogic-propertyunittypes-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts SavedSearches API
  slug: open-corelogic-savedsearches-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts TeamMembers API
  slug: open-corelogic-teammembers-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts Teams API
  slug: open-corelogic-teams-api
- collection_type: open
  name: CoreLogic Trestle RESO Web API
  slug: open-corelogic-trestle-reso-web-api
- collection_type: open
  name: CoreLogic Trestle Direct Web API — CRM Contacts UserRegistry API
  slug: open-corelogic-userregistry-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cotality.com/legal/terms-of-use
- group: design
  href: https://artifacts.apis.io/corelogic/rules/corelogic-trestle-reso-web-api-rules.yml
  title: ''
  type: Spectral
  url: rules/corelogic-trestle-reso-web-api-rules.yml
- group: design
  href: https://artifacts.apis.io/corelogic/rules/corelogic-rules.yml
  title: ''
  type: Spectral
  url: rules/corelogic-rules.yml
- group: design
  href: https://artifacts.apis.io/corelogic/rules/corelogic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/corelogic-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/corelogic/rules/corelogic-direct-webapi-crm-rules.yml
  title: ''
  type: Spectral
  url: rules/corelogic-direct-webapi-crm-rules.yml
- group: agent
  href: https://artifacts.apis.io/corelogic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corelogic/data-model/corelogic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corelogic-data-model.yml
- group: design
  href: https://artifacts.apis.io/corelogic/errors/corelogic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corelogic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corelogic/conformance/corelogic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corelogic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corelogic/llms/corelogic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corelogic-llms.txt
- group: agent
  href: https://artifacts.apis.io/corelogic/well-known/corelogic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corelogic-well-known.yml
- group: other
  href: https://artifacts.apis.io/corelogic/hosts/corelogic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corelogic-hosts.yml
- group: build
  href: https://artifacts.apis.io/corelogic/integrations/corelogic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corelogic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corelogic/vendors/corelogic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corelogic-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cotality.com/insights
- group: other
  href: https://artifacts.apis.io/corelogic/capabilities/corelogic-capability-edges.yml
  title: CoreLogic (Cotality) Business Capability Map
  type: CapabilityMap
  url: capabilities/corelogic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corelogic/agentic-access/corelogic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corelogic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/corelogic/security/corelogic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corelogic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/corelogic/authentication/corelogic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corelogic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corelogic/scopes/corelogic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corelogic-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corelogic
- group: company
  title: ''
  type: Website
  url: https://www.cotality.com
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.corelogic.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.corelogic.com
- group: start
  title: ''
  type: DeveloperPortalAPAC
  url: https://developer.corelogic.asia/
- group: docs
  title: ''
  type: Documentation
  url: https://trestle-documentation.corelogic.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://trestle-documentation.corelogic.com/webapi.html
- group: auth
  title: ''
  type: Authorization
  url: https://trestle-documentation.corelogic.com/webapi.html
- group: auth
  title: ''
  type: TokenEndpoint
  url: https://api.cotality.com/trestle/oidc/connect/token
- group: other
  title: ''
  type: BaseURL
  url: https://api.cotality.com/trestle/odata
- group: operate
  title: ''
  type: SupportEmail
  url: mailto:trestlesupport@cotality.com
- group: operate
  title: ''
  type: SupportPage
  url: https://www.cotality.com/support
- group: start
  title: ''
  type: Login
  url: https://developer.corelogic.asia/user/sign-in
- group: start
  title: ''
  type: Signup
  url: https://developer.corelogic.asia/signup
- group: design
  href: https://artifacts.apis.io/corelogic/vocabulary/corelogic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corelogic-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/corelogic/json-ld/corelogic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corelogic-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/corelogic/plans/corelogic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corelogic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corelogic/rate-limits/corelogic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corelogic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corelogic/finops/corelogic-finops.yml
  title: ''
  type: FinOps
  url: finops/corelogic-finops.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cotality.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cotality
- group: company
  title: ''
  type: News
  url: https://www.cotality.com/news
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.corelogic.asia/llms.txt
- group: other
  href: https://artifacts.apis.io/corelogic/privacy/corelogic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corelogic-privacy-policy.yml
- group: docs
  title: Trestle WebAPI Reference (OData conventions + Trestle extensions)
  type: APIReference
  url: https://trestle-documentation.corelogic.com/webapi-reference.html
coverage:
  checked: '2026-12-08'
  detail: Documentation is served as HTML with JavaScript rendering and no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://docs.cotality.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-23'
description: CoreLogic — rebranded as Cotality in 2025 — is a property data and analytics company providing real estate, mortgage, tax, hazard, and climate-risk information across approximately 99% of U.S. residential properties plus operations in Australia, New Zealand, the United Kingdom, Canada, Germany, and India. The company was taken private by Stone Point Capital and Insight Partners in June 2021 in a $6B transaction. The primary public developer surface is Trestle (trestle-documentation.corelogic.com / api.cotality.com), which delivers MLS listing, member, office, media, and team data via a RESO Web API 2.0 / OData 4.0 endpoint, a RETS 1.8 endpoint, and a Direct Web API for Matrix CRM and MLO (member loan officer) integrations. Most other Cotality data products — 360 Property Data, Climate Risk Analytics, Discovery Platform — are delivered through cloud data shares (AWS, Databricks, Google Cloud, Azure, Snowflake) and SFTP rather than self-service REST APIs and are gated behind enterprise
  sales.
examples:
- key_count: 9
  name: CoreLogic (Cotality) Climate Risk Score Example
  slug: corelogic-climate-risk-score-example
- key_count: 2
  name: CoreLogic (Cotality) Direct Webapi Create Contact Example
  slug: corelogic-direct-webapi-create-contact-example
- key_count: 2
  name: CoreLogic (Cotality) Trestle Oauth Token Example
  slug: corelogic-trestle-oauth-token-example
- key_count: 2
  name: CoreLogic (Cotality) Trestle Query Media Example
  slug: corelogic-trestle-query-media-example
- key_count: 2
  name: CoreLogic (Cotality) Trestle Query Property Example
  slug: corelogic-trestle-query-property-example
finops:
- has_sources: true
  method: generated
  name: CoreLogic (Cotality) Finops
  primary_unit: ''
  service_category: Property & Climate Risk Data
  slug: corelogic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corelogic.png
json_schemas:
- name: CoreLogic Climate Risk Score
  property_count: 9
  slug: corelogic-climate-risk
- name: Direct Web API CRM Contact
  property_count: 10
  slug: corelogic-contact
- name: EmailHistory
  property_count: 5
  slug: corelogic-email-history
- name: List
  property_count: 5
  slug: corelogic-list
- name: MediaCollection
  property_count: 4
  slug: corelogic-media-collection
- name: RESO Media
  property_count: 9
  slug: corelogic-media
- name: MemberCollection
  property_count: 4
  slug: corelogic-member-collection
- name: RESO Member
  property_count: 11
  slug: corelogic-member
- name: OfficeCollection
  property_count: 4
  slug: corelogic-office-collection
- name: RESO Office
  property_count: 10
  slug: corelogic-office
- name: PortalContent
  property_count: 7
  slug: corelogic-portal-content
- name: PropertyCollection
  property_count: 4
  slug: corelogic-property-collection
- name: RESO Property
  property_count: 27
  slug: corelogic-property
- name: SavedSearch
  property_count: 6
  slug: corelogic-saved-search
json_structures:
- name: CoreLogic (Cotality) Property Structure
  property_count: 0
  slug: corelogic-property-structure
jsonld:
- class_count: 67
  name: Corelogic Context
  property_count: 0
  slug: corelogic-context
layout: provider
modified: '2026-10-06'
name: CoreLogic (Cotality)
nav: Providers
network: true
overview: 'CoreLogic (Cotality) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Contacts API, DashboardAPI API, DataSystem API, and 24 more. Tagged areas include Climate Risk, CoreLogic, Cotality, Direct Web API, and Hazard Data.


  The CoreLogic (Cotality) catalog on APIs.io includes 1 JSON-LD context and 4 Spectral governance rulesets.


  CoreLogic (Cotality)''s developer surface includes engineering blog, authentication, documentation, getting-started guide, signup flow, product news, API reference, and 38 more developer resources.'
plans:
- name: CoreLogic (Cotality) Plans Pricing
  plan_count: 4
  slug: corelogic-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 8
  name: CoreLogic (Cotality) Rate Limits
  slug: corelogic-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: CoreLogic (Cotality) — direct webapi crm rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 3
  slug: corelogic-direct-webapi-crm-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CoreLogic (Cotality) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: corelogic-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: CoreLogic (Cotality) API Rules
  rule_count: 68
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 5
  slug: corelogic-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CoreLogic (Cotality) — trestle reso web api rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 4
  slug: corelogic-trestle-reso-web-api-rules
scopes:
- name: CoreLogic (Cotality) Scopes
  scope_count: 1
  slug: corelogic-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 16.6
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.29
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 67.8
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/corelogic/corelogic-2026-06-20T175025.png
security:
- kind: authentication
  name: CoreLogic (Cotality) Authentication
  slug: corelogic-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: CoreLogic (Cotality) Domain Security
  slug: corelogic-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: corelogic-create-and-fetch-saved-search-listings
  slug: corelogic-create-and-fetch-saved-search-listings
  url: https://artifacts.apis.io/corelogic/skills/corelogic-create-and-fetch-saved-search-listings.md
- name: corelogic-create-and-query-lists
  slug: corelogic-create-and-query-lists
  url: https://artifacts.apis.io/corelogic/skills/corelogic-create-and-query-lists.md
- name: corelogic-create-user-registry-entry
  slug: corelogic-create-user-registry-entry
  url: https://artifacts.apis.io/corelogic/skills/corelogic-create-user-registry-entry.md
slug: corelogic
tags:
- Climate Risk
- CoreLogic
- Cotality
- Direct Web API
- Hazard Data
- Insurance Data
- Listings
- Matrix MLS
- Mortgage Data
- MLS
- OData
- One Home
- Participant Reporting
- Property Data
- Real Estate
- RESO Data Dictionary
- RESO Web API
- RETS
- Tax Data
- Trestle
- United States
- RESO
- Property Listings
- IDX
- PropTech
- Data Distribution
- Listing Syndication
website: https://www.cotality.com
---
