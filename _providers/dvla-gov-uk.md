---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Driver and Vehicle Licensing Agency (DVLA) Agentic Access
  operation_count: 12
  slug: dvla-gov-uk-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 6
apis:
- baseURL: https://driver-vehicle-licensing.api.gov.uk/thirdparty-access
  baseurl_source: declared
  description: The Authenticate User API from Driver and Vehicle Licensing Agency (DVLA) — 1 operation(s) for authenticate user.
  name: Driver and Vehicle Licensing Agency (DVLA) Authenticate User API
  slug: dvla-gov-uk-authenticate-user-api
- baseURL: https://driver-vehicle-licensing.api.gov.uk/thirdparty-access
  baseurl_source: declared
  description: The Change API Key API from Driver and Vehicle Licensing Agency (DVLA) — 1 operation(s) for change api key.
  name: Driver and Vehicle Licensing Agency (DVLA) Change API Key API
  slug: dvla-gov-uk-change-api-key-api
- baseURL: https://driver-vehicle-licensing.api.gov.uk/thirdparty-access
  baseurl_source: declared
  description: The Change Password API from Driver and Vehicle Licensing Agency (DVLA) — 1 operation(s) for change password.
  name: Driver and Vehicle Licensing Agency (DVLA) Change Password API
  slug: dvla-gov-uk-change-password-api
- baseURL: https://driver-vehicle-licensing.api.gov.uk/full-driver-enquiry
  baseurl_source: declared
  description: The Full Driver Enquiry API API from Driver and Vehicle Licensing Agency (DVLA) — 1 operation(s) for full driver enquiry api.
  name: Driver and Vehicle Licensing Agency (DVLA) Full Driver Enquiry API
  slug: dvla-gov-uk-full-driver-enquiry-api-api
- baseURL: https://driver-vehicle-licensing.api.gov.uk/thirdparty-access
  baseurl_source: declared
  description: The New Password API from Driver and Vehicle Licensing Agency (DVLA) — 1 operation(s) for new password.
  name: Driver and Vehicle Licensing Agency (DVLA) New Password API
  slug: dvla-gov-uk-new-password-api
- baseURL: https://uat.driver-vehicle-licensing.api.gov.uk/print-request
  baseurl_source: declared
  description: The Print API from Driver and Vehicle Licensing Agency (DVLA) — 3 operation(s) for print.
  name: Driver and Vehicle Licensing Agency (DVLA) Print API
  slug: dvla-gov-uk-print-api
- baseURL: https://uat.driver-vehicle-licensing.api.gov.uk/drivers-renewal
  baseurl_source: declared
  description: Renewal API
  name: Driver and Vehicle Licensing Agency (DVLA) Renewal API
  slug: dvla-gov-uk-renewal-api
- baseURL: https://driver-vehicle-licensing.api.gov.uk/vehicle-enquiry
  baseurl_source: declared
  description: The vehicle API from Driver and Vehicle Licensing Agency (DVLA) — 1 operation(s) for vehicle.
  name: Driver and Vehicle Licensing Agency (DVLA) Vehicle API
  slug: dvla-gov-uk-vehicle-api
- baseURL: https://driver-vehicle-licensing.api.gov.uk/kadoe
  baseurl_source: declared
  description: The Vehicle Keeper API from Driver and Vehicle Licensing Agency (DVLA) — 1 operation(s) for vehicle keeper.
  name: Driver and Vehicle Licensing Agency (DVLA) Vehicle Keeper API
  slug: dvla-gov-uk-vehicle-keeper-api
artifact_total: 36
common:
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/downloads/
- group: agent
  href: https://artifacts.apis.io/dvla-gov-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dvla-gov-uk/agentic-access/dvla-gov-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dvla-gov-uk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/dvla-gov-uk/rate-limits/dvla-gov-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dvla-gov-uk-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/rules/dvla-gov-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/dvla-gov-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/json-ld/dvla-gov-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dvla-gov-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/vocabulary/dvla-gov-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dvla-gov-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/data-model/dvla-gov-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dvla-gov-uk-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dvla-gov-uk/changelog/dvla-gov-uk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dvla-gov-uk-changelog.yml
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/conventions/dvla-gov-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dvla-gov-uk-conventions.yml
- group: start
  href: https://artifacts.apis.io/dvla-gov-uk/sandbox/dvla-gov-uk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dvla-gov-uk-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gov.uk/help/report-vulnerability
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/lifecycle/dvla-gov-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dvla-gov-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/errors/dvla-gov-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dvla-gov-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dvla-gov-uk/conformance/dvla-gov-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dvla-gov-uk-conformance.yml
- group: other
  href: https://artifacts.apis.io/dvla-gov-uk/hosts/dvla-gov-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dvla-gov-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/dvla-gov-uk/vendors/dvla-gov-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dvla-gov-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dvla-gov-uk/authentication/dvla-gov-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dvla-gov-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dvla-gov-uk/security/dvla-gov-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dvla-gov-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dvla-gov-uk/security/dvla-gov-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dvla-gov-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer-portal.driver-vehicle-licensing.api.gov.uk
- group: docs
  title: ''
  type: Documentation
  url: https://developer-portal.driver-vehicle-licensing.api.gov.uk/availableapis.html
- group: operate
  title: ''
  type: Support
  url: https://developer-portal.driver-vehicle-licensing.api.gov.uk/support.html
- group: company
  title: ''
  type: Blog
  url: https://dvladigital.blog.gov.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dvla
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gov.uk/government/publications/dvla-privacy-policy
created: '2026-11-10'
description: 'The Driver and Vehicle Licensing Agency (DVLA) is the UK government executive agency that holds driver and vehicle records for Great Britain. Its API Developer Portal (beta) publishes OpenAPI 3.0 specifications for six APIs on driver-vehicle-licensing.api.gov.uk: Authentication, Access to Driver Data, Driving Licence Renewal, Keeper At Date Of Event (KADOE), Print Request and the Vehicle Enquiry Service, each with a UAT test environment and per-client usage plans.'
image: https://developer-portal.driver-vehicle-licensing.api.gov.uk/assets/govuk/assets/rebrand/images/govuk-icon-180.png
json_schemas:
- name: AuthRequest
  property_count: 2
  slug: dvla-gov-uk-auth-request
- name: AuthResponse
  property_count: 1
  slug: dvla-gov-uk-auth-response
- name: ChangeApiKeyResponse
  property_count: 1
  slug: dvla-gov-uk-change-api-key-response
- name: ChangePasswordRequest
  property_count: 4
  slug: dvla-gov-uk-change-password-request
- name: DrivingLicenceRenewalRequest
  property_count: 16
  slug: dvla-gov-uk-driving-licence-renewal-request
- name: DrivingLicenceRenewalResponse
  property_count: 2
  slug: dvla-gov-uk-driving-licence-renewal-response
- name: drivingLicenceRequest
  property_count: 4
  slug: dvla-gov-uk-driving-licence-request
- name: Empty Schema
  property_count: 0
  slug: dvla-gov-uk-empty
- name: KadoeRequest
  property_count: 7
  slug: dvla-gov-uk-kadoe-request
- name: KadoeResponse
  property_count: 13
  slug: dvla-gov-uk-kadoe-response
- name: NewPasswordRequest
  property_count: 2
  slug: dvla-gov-uk-new-password-request
- name: PrintJobCreationResponse
  property_count: 1
  slug: dvla-gov-uk-print-job-creation-response
- name: PrintJobRequest
  property_count: 5
  slug: dvla-gov-uk-print-job-request
- name: PrintJobResponse
  property_count: 16
  slug: dvla-gov-uk-print-job-response
- name: UploadFileResponse
  property_count: 2
  slug: dvla-gov-uk-upload-file-response
- name: VehicleRequest
  property_count: 1
  slug: dvla-gov-uk-vehicle-request
- name: Vehicle
  property_count: 26
  slug: dvla-gov-uk-vehicle
jsonld:
- class_count: 66
  name: Dvla Gov Uk Context
  property_count: 195
  slug: dvla-gov-uk-context
layout: provider
modified: '2026-11-10'
name: Driver and Vehicle Licensing Agency (DVLA)
nav: Providers
network: true
overview: 'Driver and Vehicle Licensing Agency (DVLA) publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authenticate User API, Change API Key API, Change Password API, and 6 more. Tagged areas include Company, Government, United Kingdom, Vehicles, and Driving Licences.


  The Driver and Vehicle Licensing Agency (DVLA) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Driver and Vehicle Licensing Agency (DVLA)''s developer surface includes changelog, sandbox, authentication, documentation, support, engineering blog, and 20 more developer resources.'
plans:
- name: Driver and Vehicle Licensing Agency (DVLA) Plans Pricing
  plan_count: 0
  slug: dvla-gov-uk-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Driver and Vehicle Licensing Agency (DVLA) Rate Limits
  slug: dvla-gov-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Driver and Vehicle Licensing Agency (DVLA) API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 6
  slug: dvla-gov-uk-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.51
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 41.3
    discoverability: 71.4
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Driver and Vehicle Licensing Agency (DVLA) Authentication
  slug: dvla-gov-uk-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Driver and Vehicle Licensing Agency (DVLA) Domain Security
  slug: dvla-gov-uk-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Driver and Vehicle Licensing Agency (DVLA) Vulnerability Disclosure
  slug: dvla-gov-uk-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: dvla-print-job
  slug: dvla-gov-uk-print-job
  url: https://artifacts.apis.io/dvla-gov-uk/skills/dvla-gov-uk-print-job.md
- name: dvla-vehicle-lookup
  slug: dvla-gov-uk-vehicle-lookup
  url: https://artifacts.apis.io/dvla-gov-uk/skills/dvla-gov-uk-vehicle-lookup.md
slug: dvla-gov-uk
tags:
- Company
- Government
- United Kingdom
- Vehicles
- Driving Licences
- Transportation
- Public Sector
website: https://developer-portal.driver-vehicle-licensing.api.gov.uk
---
