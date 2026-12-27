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
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: NHS API Agentic Access
  operation_count: 50
  slug: nhs-api-agentic-access
  summary_line: 50 operations · 22 acting
api_count: 3
apis:
- description: Retrieve documents held at a patient's registered GP practice, such as letters, discharge summaries, and other clinical documents stored in GP systems. Used alongside the Access Record Structured API.
  name: GP Connect Access Document - FHIR API
  slug: gp-connect-access-document-fhir-api
- description: Real-time tracking of prescriptions within the Electronic Prescription Service. Enables authorised users to retrieve details about prescription status and dispensation progress without writing to EPS.
  name: EPS Prescription Tracker - FHIR API
  slug: eps-prescription-tracker-fhir-api
- description: Send booking and referral information between NHS service providers using the NHS Booking and Referral Standard (BaRS). Enables sharing of clinical and administrative data to support transfer of care.
  name: Booking and Referral - FHIR API
  slug: booking-and-referral-fhir-api
- description: Retrieve NHS-approved health information content (conditions, medicines, treatments, live well articles) for syndication into third-party apps and services. Returns structured content with HTML and me
  name: NHS Website Content API
  slug: nhs-website-content-api
- description: Access data from the NHS Waiting List Minimum Data Set (WLMDS), the national electronic database of NHS patient waiting list records. Supports performance monitoring and patient pathway management for
  name: Elective Waiting List API
  slug: elective-waiting-list-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The CodeSystem API from NHS API — 2 operation(s) for codesystem.
  name: NHS API CodeSystem API
  slug: nhs-api-codesystem-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The List{id} API from NHS API — 1 operation(s) for list{id}.
  name: NHS API List{id} API
  slug: nhs-api-list-id-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The Metadata API from NHS API — 1 operation(s) for metadata.
  name: NHS API Metadata API
  slug: nhs-api-metadata-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The Organization API from NHS API — 2 operation(s) for organization.
  name: NHS API Organization API
  slug: nhs-api-organization-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The OrganizationAffiliation API from NHS API — 2 operation(s) for organizationaffiliation.
  name: NHS API OrganizationAffiliation API
  slug: nhs-api-organizationaffiliation-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The R4 API from NHS API — 6 operation(s) for r4.
  name: NHS API R4 API
  slug: nhs-api-r4-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The STU3 API from NHS API — 32 operation(s) for stu3.
  name: NHS API STU3 API
  slug: nhs-api-stu3-api
- baseURL: https://api.service.nhs.uk/personal-demographics
  baseurl_source: declared
  description: The ValueSet API from NHS API — 2 operation(s) for valueset.
  name: NHS API ValueSet API
  slug: nhs-api-valueset-api
artifact_total: 32
collections:
- collection_type: open
  name: e-Referrals Service CodeSystem API
  slug: open-nhs-api-codesystem-api
- collection_type: open
  name: e-Referrals Service CodeSystem List{id} API
  slug: open-nhs-api-list-id-api
- collection_type: open
  name: e-Referrals Service CodeSystem Metadata API
  slug: open-nhs-api-metadata-api
- collection_type: open
  name: e-Referrals Service CodeSystem Organization API
  slug: open-nhs-api-organization-api
- collection_type: open
  name: e-Referrals Service CodeSystem OrganizationAffiliation API
  slug: open-nhs-api-organizationaffiliation-api
- collection_type: open
  name: e-Referrals Service CodeSystem R4 API
  slug: open-nhs-api-r4-api
- collection_type: open
  name: e-Referrals Service CodeSystem STU3 API
  slug: open-nhs-api-stu3-api
- collection_type: open
  name: e-Referrals Service CodeSystem ValueSet API
  slug: open-nhs-api-valueset-api
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nhs.uk/nhs-services/vaccine-record/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.nhs.uk/
- group: other
  href: https://artifacts.apis.io/nhs-api/capabilities/nhs-api-capability-edges.yml
  title: NHS API Business Capability Map
  type: CapabilityMap
  url: capabilities/nhs-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nhs-api/agentic-access/nhs-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nhs-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nhs-api/security/nhs-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nhs-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nhs-api/security/nhs-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nhs-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nhs-api/authentication/nhs-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nhs-api-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://digital.nhs.uk/developer
- group: other
  title: ''
  type: APICatalogue
  url: https://digital.nhs.uk/developer/api-catalogue
- group: docs
  title: ''
  type: Documentation
  url: https://digital.nhs.uk/developer/guides-and-documentation
- group: auth
  title: ''
  type: Authentication
  url: https://digital.nhs.uk/developer/guides-and-documentation/security-and-authorisation
- group: start
  title: ''
  type: GettingStarted
  url: https://digital.nhs.uk/developer/guides-and-documentation/onboarding-process
- group: other
  title: ''
  type: DigitalAssurance
  url: https://digital.nhs.uk/developer/assurance/digital-assurance-for-apis-and-services
- group: operate
  title: ''
  type: Community
  url: https://developer.community.nhs.uk/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/NHSDigital
- group: other
  title: ''
  type: APIPolicies
  url: https://digital.nhs.uk/developer/guides-and-documentation/api-policies-and-best-practice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onboarding.prod.api.platform.nhs.uk/PolicyPages/TermsOfUsePolicy
- group: operate
  title: ''
  type: Status
  url: https://status.digital.nhs.uk/
- group: commercial
  href: https://artifacts.apis.io/nhs-api/terms/nhs-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nhs-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nhs-api/eligibility/nhs-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nhs-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nhs-api/data-license/nhs-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nhs-api-data-license.yml
created: '2026-06-13'
description: NHS England's API management platform provides FHIR R4 and REST APIs for healthcare interoperability across the NHS. The platform covers GP Connect (appointment management and access record), Personal Demographics Service, Electronic Prescription Service, Summary Care Records, NHS login (OpenID Connect for citizens), Booking and Referral, Organisation Data Service, and content syndication. APIs are managed via NHS England's Apigee-based API platform and are targeted at system suppliers, NHS organisations, and accredited third-party healthcare application developers.
examples:
- key_count: 7
  name: E Referral Worklist Response
  slug: e-referral-worklist-response
- key_count: 7
  name: Organisation Search Response
  slug: organisation-search-response
- key_count: 10
  name: Patient Demographics Response
  slug: patient-demographics-response
image: https://digital.nhs.uk/svg/nhs-logo.svg
json_schemas:
- name: NHS Organisation (ODS FHIR R4)
  property_count: 10
  slug: nhs-organisation
- name: NHS Patient Demographics (PDS FHIR R4)
  property_count: 12
  slug: nhs-patient-demographics
jsonld:
- class_count: 0
  name: Nhs Api Context
  property_count: 0
  slug: nhs-api
layout: provider
modified: '2026-06-13'
name: NHS API
nav: Providers
network: true
overview: 'NHS API publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including CodeSystem API, List{id} API, Metadata API, and 10 more. Tagged areas include Healthcare, FHIR, NHS, United Kingdom, and HL7.


  The NHS API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NHS API''s developer surface includes authentication, developer portal, documentation, getting-started guide, status page, and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NHS API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nhs-api-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.79
  coverage:
    artifact_dirs: 22
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 53.2
    developer_ergonomics: 50.0
    discoverability: 71.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nhs-api/nhs-api-2026-08-07T185236.png
security:
- kind: authentication
  name: NHS API Authentication
  slug: nhs-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NHS API Domain Security
  slug: nhs-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NHS API Vulnerability Disclosure
  slug: nhs-api-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: nhs-api
tags:
- Healthcare
- FHIR
- NHS
- United Kingdom
- HL7
- Electronic Prescriptions
- Patient Demographics
- GP Connect
- NHS Login
- Interoperability
website: https://www.nhs.uk/
---
