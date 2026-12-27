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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
  score: 30.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Authorize API from Sun Life — 1 operation(s) for authorize.
  name: Sun Life Authorize API
  slug: sun-life-authorize-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Callback API from Sun Life — 1 operation(s) for callback.
  name: Sun Life Callback API
  slug: sun-life-callback-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Coverage API from Sun Life — 5 operation(s) for coverage.
  name: Sun Life Coverage API
  slug: sun-life-coverage-api
- baseURL: https://api.dentaquest.com/FhirProviderDirectory
  baseurl_source: contract
  description: The Endpoint API from Sun Life — 5 operation(s) for endpoint.
  name: Sun Life Endpoint API
  slug: sun-life-endpoint-api
- baseURL: https://api.dentaquest.com/FhirProviderDirectory
  baseurl_source: contract
  description: The Location API from Sun Life — 5 operation(s) for location.
  name: Sun Life Location API
  slug: sun-life-location-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Metadata API from Sun Life — 1 operation(s) for metadata.
  name: Sun Life Metadata API
  slug: sun-life-metadata-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Organization API from Sun Life — 5 operation(s) for organization.
  name: Sun Life Organization API
  slug: sun-life-organization-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Patient API from Sun Life — 5 operation(s) for patient.
  name: Sun Life Patient API
  slug: sun-life-patient-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Practitioner API from Sun Life — 5 operation(s) for practitioner.
  name: Sun Life Practitioner API
  slug: sun-life-practitioner-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The RelatedPerson API from Sun Life — 5 operation(s) for relatedperson.
  name: Sun Life Related Person API
  slug: sun-life-relatedperson-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Token API from Sun Life — 1 operation(s) for token.
  name: Sun Life Token API
  slug: sun-life-token-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  description: The Tokenhook API from Sun Life — 1 operation(s) for tokenhook.
  name: Sun Life Tokenhook API
  slug: sun-life-tokenhook-api
- baseURL: https://api.dentaquest.com/FhirPatientAccess/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Sun Life — 1 operation(s) for .well known.
  name: Sun Life .well Known API
  slug: sun-life-well-known-api
- baseURL: https://api.dentaquest.com/FhirProviderDirectory
  baseurl_source: contract
  description: The Healthcare Service API from Sun Life — 5 operation(s) for healthcare service.
  name: Sun Life Healthcare Service API
  slug: sun-life-healthcare-service-api
- baseURL: https://api.dentaquest.com/FhirProviderDirectory
  baseurl_source: contract
  description: The Insurance Plan API from Sun Life — 5 operation(s) for insurance plan.
  name: Sun Life Insurance Plan API
  slug: sun-life-insurance-plan-api
- baseURL: https://api.dentaquest.com/FhirProviderDirectory
  baseurl_source: contract
  description: The Practitioner Role API from Sun Life — 5 operation(s) for practitioner role.
  name: Sun Life Practitioner Role API
  slug: sun-life-practitioner-role-api
artifact_total: 25
collections:
- collection_type: open
  name: FHIR Metadata
  slug: open-sun-life-dentaquest-fhir-metadata
- collection_type: open
  name: Fhir Patient Access
  slug: open-sun-life-dentaquest-fhir-patient-access
- collection_type: open
  name: Fhir Provider Directory
  slug: open-sun-life-dentaquest-fhir-provider-directory
common:
- group: other
  href: https://artifacts.apis.io/sun-life/capabilities/sun-life-capability-edges.yml
  title: Sun Life Business Capability Map
  type: CapabilityMap
  url: capabilities/sun-life-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sun-life/overlays/sun-life-dentaquest-fhir-patient-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sun-life-dentaquest-fhir-patient-access-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sun-life/skills/sun-life-dentaquest-patient-access-smart-launch.md
  title: ''
  type: AgentSkill
  url: skills/sun-life-dentaquest-patient-access-smart-launch.md
- group: other
  href: https://artifacts.apis.io/sun-life/overlays/sun-life-dentaquest-fhir-provider-directory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sun-life-dentaquest-fhir-provider-directory-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sun-life/skills/sun-life-dentaquest-provider-directory-search.md
  title: ''
  type: AgentSkill
  url: skills/sun-life-dentaquest-provider-directory-search.md
- group: other
  href: https://artifacts.apis.io/sun-life/overlays/sun-life-dentaquest-fhir-metadata-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sun-life-dentaquest-fhir-metadata-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/sun-life/security/sun-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sun-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sunlife.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.sunlife.com/en/about-us/
- group: other
  title: ''
  type: Canada
  url: https://www.sunlife.ca/
- group: other
  title: ''
  type: UnitedStates
  url: https://www.sunlife.com/us/en/
- group: other
  title: ''
  type: DigitalCapabilities
  url: https://www.sunlife.com/us/en/employers/products-and-services/digital-capabilities/
- group: build
  title: ''
  type: PartnerIntegrations
  url: https://www.sunlife.com/us/en/employers/products-and-services/digital-capabilities/sun-life-link/
- group: start
  title: ''
  type: EmployerPortal
  url: https://www.sunlife.com/us/en/employers/products-and-services/digital-capabilities/sun-life-connect/
- group: start
  title: ''
  type: MemberPortal
  url: https://www.sunlife.com/us/en/employers/products-and-services/digital-capabilities/member-portal/
- group: start
  title: ''
  type: Onboarding
  url: https://www.sunlife.com/us/en/employers/products-and-services/digital-capabilities/sun-life-onboard/
- group: other
  title: ''
  type: WhitePapers
  url: https://www.sunlife.com/us/en/employers/products-and-services/digital-capabilities/sun-life-link/navigating-connectivity-in-benefits-administration/
- group: other
  title: ''
  type: SignIn
  url: https://login.sunlifeconnect.com/commonlogin/
- group: operate
  title: ''
  type: AdvisorCommunity
  url: https://connect.sunlife.ca/s/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.sunlife.com/en/investors/
- group: company
  title: ''
  type: News
  url: https://www.sunlife.com/en/newsroom/
- group: company
  title: ''
  type: Careers
  url: https://www.sunlife.com/en/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sun-life-financial
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.dentaquest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dentaquest.com/en/interoperability-api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.dentaquest.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dentaquest.com/en/interoperability-api
- group: start
  title: Request DentaQuest API access
  type: SignUp
  url: https://dentaquest.logicmanager.com/incidents/?t=1241&p=215&k=F0E3BD92F157F9B73EDE82834286E7CEA4044134B39D92AC3EE7E56392194241
- group: operate
  title: ''
  type: Support
  url: https://www.dentaquest.com/en/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dentaquest.com/en/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dentaquest.com/en/policies/internet-privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.dentaquest.com/en/policies/hipaa-privacy-policy
- group: auth
  href: https://artifacts.apis.io/sun-life/authentication/sun-life-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sun-life-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sun-life/scopes/sun-life-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sun-life-scopes.yml
- group: other
  href: https://artifacts.apis.io/sun-life/well-known/sun-life-dentaquest-okta-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/sun-life-dentaquest-okta-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/sun-life/well-known/sun-life-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sun-life-well-known.yml
- group: design
  href: https://artifacts.apis.io/sun-life/conformance/sun-life-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sun-life-conformance.yml
- group: design
  href: https://artifacts.apis.io/sun-life/errors/sun-life-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sun-life-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sun-life/lifecycle/sun-life-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sun-life-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sun-life/conventions/sun-life-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sun-life-conventions.yml
- group: design
  href: https://artifacts.apis.io/sun-life/data-model/sun-life-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sun-life-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sun-life/mcp/sun-life-mcp.yml
  title: Candidate MCP tool list (derived, not provider-published)
  type: X-MCPServerCandidate
  url: mcp/sun-life-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sun-life/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sun-life/llms/sun-life-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sun-life-llms.txt
created: '2026-07-25'
description: 'Sun Life Financial Inc. is a Canadian multinational life and health insurer and asset manager headquartered in Toronto, one of the "life trio" that dominates Canada''s insurance market alongside Manulife and Great-West Lifeco. Sun Life writes individual life insurance, individual and group health and dental coverage, group benefits, disability and absence management, annuities and retirement products, and runs a large wealth business through Sun Life Global Investments, SLC Management and MFS Investment Management, with operations across Canada, the United States, the United Kingdom, Ireland and Asia. In the United States it is a leading group benefits, stop-loss and dental carrier and owns DentaQuest. Sun Life publishes no developer portal under its own brand: its only named Sun Life API surface is Sun Life Link, a partner-gated benefits-connectivity program that exchanges evidence of insurability, plan setup, enrollment, billing and absence data with HR and benefits-administration
  platforms including Workday, ADP, UKG, PlanSource, Employee Navigator and bswift, negotiated per client rather than signed up for. The public, machine-readable APIs in the Sun Life group belong to DentaQuest, its U.S. dental subsidiary, which runs an Azure API Management developer portal at developers.dentaquest.com publishing three OpenAPI 3.0.1 definitions: a SMART-on-FHIR Patient Access API, a Da Vinci PDex Plan-Net Provider Directory API and an anonymous FHIR CapabilityStatement endpoint, all released under the CMS Interoperability and Patient Access Final Rule (CMS-9115-F) and served for both the DentaQuest and Delta Dental of Massachusetts brands. Canada''s supervisory split between OSFI and the provincial conduct regulators, and the exclusion of insurance from Consumer-Driven Banking, means no open-insurance mandate creates a forcing function for a public Sun Life API in its home market; the U.S. CMS mandate is what produced the only public one.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Sun Life
nav: Providers
network: true
overview: 'Sun Life publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authorize API, Callback API, Coverage API, and 13 more. Tagged areas include Insurance, Canada, Life Insurance, Health Insurance, and Employee Benefits.


  The Sun Life catalog on APIs.io includes 1 Spectral governance ruleset.


  Sun Life''s developer surface includes product news, documentation, API reference, getting-started guide, signup flow, support, authentication, and 37 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Sun Life API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: sun-life-rules
scopes:
- name: Sun Life Scopes
  scope_count: 5
  slug: sun-life-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.05
      facet: regulatory
      mean: 16.6
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 41.9
    developer_ergonomics: 55.2
    discoverability: 80.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sun-life/sun-life-2026-08-17T082154.png
security:
- kind: authentication
  name: Sun Life Authentication
  slug: sun-life-authentication
  summary_line: oauth2/openIdConnect/apiKey · 4 schemes
- kind: domain-security
  name: Sun Life Domain Security
  slug: sun-life-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: DentaQuest Patient Access — SMART on FHIR standalone launch
  slug: sun-life-dentaquest-patient-access-smart-launch
  url: https://artifacts.apis.io/sun-life/skills/sun-life-dentaquest-patient-access-smart-launch.md
- name: DentaQuest Provider Directory — find an in-network dentist
  slug: sun-life-dentaquest-provider-directory-search
  url: https://artifacts.apis.io/sun-life/skills/sun-life-dentaquest-provider-directory-search.md
slug: sun-life
tags:
- Insurance
- Canada
- Life Insurance
- Health Insurance
- Employee Benefits
- Group Benefits
- Dental Insurance
- Disability
- Wealth Management
- Financial Services
- Carrier
- FHIR
- Patient Access
- Provider Directory
- Interoperability
- CMS-9115-F
- Denta Quest
- SMART on FHIR
- Dental Benefits
website: https://www.sunlife.com/
---
