---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Green Button Alliance Agentic Access
  operation_count: 23
  slug: green-button-alliance-agentic-access
  summary_line: 23 operations · 7 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: The Third Party side of the OpenESPI reference implementation — ApplicationInformation, Authorization and RetailCustomer operations documented as legacy Swagger 1.2 resource listings served from GBA's
  name: Green Button Third Party (OpenESPI) API
  slug: green-button-third-party-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: declared
  description: The ApplicationInformation API from Green Button Alliance — 2 operation(s) for applicationinformation.
  name: Green Button Alliance Application Information API
  phrasing_intents:
  - id: findApplicationInformations
    intent: List application information records
    question: Which applications have registered with the Green Button Alliance recently?
  - id: getApplicationInformation
    intent: Get an application information record
    question: What details are stored for one application information record?
  phrasing_ops: 2
  slug: green-button-alliance-applicationinformation-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: declared
  description: Authorization endpoints
  name: Green Button Alliance Authorization API
  phrasing_intents:
  - id: findAuthorizations
    intent: Find data-sharing authorizations
    question: Which data-sharing authorizations have been issued to my app?
  - id: getAuthorization
    intent: Retrieve one data-sharing authorization
    question: How do I look up a single data-sharing authorization by ID?
  phrasing_ops: 2
  slug: green-button-alliance-authorization-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: declared
  description: Batch data transfer endpoints
  name: Green Button Alliance Batch API
  phrasing_intents:
  - id: downloadBulkData
    intent: Download a bulk data transfer
    question: How do I download a bulk data transfer by its ID?
  phrasing_ops: 1
  slug: green-button-alliance-batch-api
- baseURL: https://authorization.greenbuttonalliance.org
  baseurl_source: contract
  description: Integration with OpenESPI DataCustodian
  name: Green Button Alliance DataCustodian Integration API
  phrasing_intents:
  - id: postApiV1DatacustodianVerifyUser
    intent: Verify a user with the DataCustodian
    question: How do I authenticate a user against the DataCustodian?
  - id: getApiV1DatacustodianCustomersByCustomerId
    intent: Get a customer's profile from the DataCustodian
    question: What profile information does the DataCustodian hold for a customer?
  - id: getApiV1DatacustodianCustomersByCustomerIdUsagePoints
    intent: List a customer's usage points
    question: Which meters or usage points does a customer have?
  - id: getApiV1DatacustodianHealth
    intent: Check the DataCustodian integration health
    question: Is the DataCustodian integration up?
  phrasing_ops: 4
  slug: green-button-alliance-datacustodian-integration-api
- baseURL: https://authorization.greenbuttonalliance.org
  baseurl_source: contract
  description: Manage OAuth2 client registrations
  name: Green Button Alliance OAuth2 Client Management API
  phrasing_intents:
  - id: getApiV1Oauth2Clients
    intent: List registered OAuth2 clients
    question: Which OAuth2 clients are registered with the authorization server?
  - id: postApiV1Oauth2Clients
    intent: Register a new OAuth2 client
    question: How do I register a new OAuth2 client for my application?
  - id: getApiV1Oauth2ClientsByClientId
    intent: Get an OAuth2 client
    question: What redirect URIs and scopes does a particular OAuth2 client have?
  - id: putApiV1Oauth2ClientsByClientId
    intent: Update an OAuth2 client
    question: How do I change the redirect URIs of an existing OAuth2 client?
  - id: deleteApiV1Oauth2ClientsByClientId
    intent: Delete an OAuth2 client
    question: How do I remove an OAuth2 client from the authorization server?
  - id: getApiV1Oauth2ClientsByClientIdMetrics
    intent: Get usage metrics for a client
    question: How many authorization requests has a given OAuth2 client made?
  phrasing_ops: 6
  slug: green-button-alliance-oauth2-client-management-api
- baseURL: https://authorization.greenbuttonalliance.org
  baseurl_source: contract
  description: Standard OAuth2 endpoints
  name: Green Button Alliance OAuth2 Standard API
  phrasing_intents:
  - id: getOauth2Authorize
    intent: Start an OAuth2 authorization flow
    question: How do I send a user to the authorization server to get an authorization code?
  - id: postOauth2Token
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: postOauth2Introspect
    intent: Check whether a token is active
    question: Is a given access token still valid?
  - id: postOauth2Revoke
    intent: Revoke a token
    question: How do I invalidate a leaked access token?
  phrasing_ops: 4
  slug: green-button-alliance-oauth2-standard-api
- baseURL: https://authorization.greenbuttonalliance.org
  baseurl_source: contract
  description: OpenID Connect endpoints
  name: Green Button Alliance OIDC API
  phrasing_intents:
  - id: getUserinfo
    intent: Get the user behind a token
    question: How do I get the user information for the token I just exchanged?
  - id: postUserinfo
    intent: Get user info with a token in the body
    question: Can I pass the access token in the body instead of the header?
  phrasing_ops: 2
  slug: green-button-alliance-oidc-api
- baseURL: https://sandbox.greenbuttonalliance.org:8443/DataCustodian
  baseurl_source: declared
  description: Usage Point endpoints
  name: Green Button Alliance Usage Point API
  phrasing_intents:
  - id: findUsagePoints
    intent: List usage points
    question: Which meters have usage points I can read?
  - id: getUsagePoint
    intent: Get a usage point
    question: How do I look up one usage point by ID?
  phrasing_ops: 2
  slug: green-button-alliance-usagepoint-api
artifact_total: 29
asyncapis:
- description: ''
  name: Green Button Alliance Webhooks
  slug: green-button-alliance-webhooks
collections:
- collection_type: open
  name: Green Button Resource Server ApplicationInformation API Documentation
  slug: open-green-button-alliance-application-information
- collection_type: open
  name: OpenESPI Authorization Server API
  slug: open-green-button-alliance-authorization-server
- collection_type: open
  name: Green Button API Documentation
  slug: open-green-button-alliance-green-button-api
common:
- group: commercial
  href: https://artifacts.apis.io/green-button-alliance/plans/green-button-alliance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/green-button-alliance-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/green-button-alliance/capabilities/green-button-alliance-capability-edges.yml
  title: Green Button Alliance Business Capability Map
  type: CapabilityMap
  url: capabilities/green-button-alliance-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/green-button-alliance/overlays/green-button-alliance-green-button-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/green-button-alliance-green-button-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/green-button-alliance/overlays/green-button-alliance-application-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/green-button-alliance-application-information-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/GreenButtonAlliance/OpenAPI-Green-Button-Documentation/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/GreenButtonAlliance/OpenAPI-Green-Button-Documentation/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/green-button-alliance/agentic-access/green-button-alliance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/green-button-alliance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/green-button-alliance/security/green-button-alliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-button-alliance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/green-button-alliance/scopes/green-button-alliance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/green-button-alliance-scopes.yml
- group: auth
  href: https://artifacts.apis.io/green-button-alliance/authentication/green-button-alliance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/green-button-alliance-authentication.yml
- group: design
  href: https://artifacts.apis.io/green-button-alliance/vocabulary/green-button-alliance-function-blocks.yml
  title: NAESB REQ.21 ESPI Function Blocks
  type: Vocabulary
  url: vocabulary/green-button-alliance-function-blocks.yml
- group: design
  href: https://artifacts.apis.io/green-button-alliance/conventions/green-button-alliance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/green-button-alliance-conventions.yml
- group: design
  href: https://artifacts.apis.io/green-button-alliance/errors/green-button-alliance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/green-button-alliance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/green-button-alliance/lifecycle/green-button-alliance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/green-button-alliance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/green-button-alliance/conformance/green-button-alliance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/green-button-alliance-conformance.yml
- group: design
  href: https://artifacts.apis.io/green-button-alliance/data-model/green-button-alliance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/green-button-alliance-data-model.yml
- group: operate
  href: https://artifacts.apis.io/green-button-alliance/rate-limits/green-button-alliance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/green-button-alliance-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/green-button-alliance/asyncapi/green-button-alliance-webhooks.yml
  title: Green Button Data Custodian to Third Party push notifications
  type: Webhooks
  url: asyncapi/green-button-alliance-webhooks.yml
- group: build
  href: https://artifacts.apis.io/green-button-alliance/examples/_index.yml
  title: Published ESPI wire-contract fixtures
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/green-button-alliance/skills/_index.yml
  title: Green Button Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/green-button-alliance/mcp/green-button-alliance-mcp.yml
  title: Candidate MCP tool surface (derived, not published)
  type: X-MCPServerCandidate
  url: mcp/green-button-alliance-mcp.yml
- group: build
  href: https://artifacts.apis.io/green-button-alliance/mcp/green-button-alliance-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/green-button-alliance-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/green-button-alliance/packages/green-button-alliance-packages.yml
  title: Package registry survey (no published client libraries)
  type: Packages
  url: packages/green-button-alliance-packages.yml
- group: agent
  href: https://artifacts.apis.io/green-button-alliance/well-known/green-button-alliance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/green-button-alliance-well-known.yml
- group: agent
  href: https://artifacts.apis.io/green-button-alliance/llms/green-button-alliance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/green-button-alliance-llms.txt
- group: start
  href: https://artifacts.apis.io/green-button-alliance/sandbox/green-button-alliance-sandbox.yml
  title: Sandbox status and substitutes
  type: Sandbox
  url: sandbox/green-button-alliance-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/green-button-alliance/security/green-button-alliance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/green-button-alliance-vulnerability-disclosure.yml
- group: auth
  title: OpenESPI Security Policy
  type: Security
  url: https://github.com/GreenButtonAlliance/OpenESPI-GreenButton-Java/blob/main/openespi-common/SECURITY.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.greenbuttonalliance.org/developer-resources
- group: operate
  title: Technical FAQs
  type: Support
  url: https://www.greenbuttonalliance.org/faqs-technical
- group: operate
  title: Informational FAQs
  type: Support
  url: https://www.greenbuttonalliance.org/faqs
- group: commercial
  title: Certification pricing
  type: Pricing
  url: https://www.greenbuttonalliance.org/offerings/certification
- group: start
  title: ''
  type: SignUp
  url: https://www.greenbuttonalliance.org/register
- group: start
  title: ''
  type: Login
  url: https://www.greenbuttonalliance.org/login
- group: commercial
  title: Legal - Terms & Conditions, Permitted Uses, Trademark Usage, Email Security, Hosting and Analytics
  type: TermsOfService
  url: https://www.greenbuttonalliance.org/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greenbuttonalliance.org/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.greenbuttonalliance.org/
- group: company
  title: ''
  type: About
  url: https://www.greenbuttonalliance.org/about-us
- group: docs
  title: ''
  type: Documentation
  url: https://www.greenbuttonalliance.org/developer-resources
- group: docs
  title: ''
  type: Documentation
  url: https://www.greenbuttonalliance.org/technical-info
- group: docs
  title: ''
  type: APIReference
  url: https://greenbuttonalliance.github.io/OpenESPI-GreenButton-API-Documentation/API/
- group: other
  title: Member Single Sign-On Discovery
  type: OpenIDConnect
  url: https://www.greenbuttonalliance.org/.well-known/openid-configuration
- group: auth
  title: Green Button Certification and Testing Programme
  type: Certification
  url: https://www.greenbuttonalliance.org/testing
- group: auth
  title: ''
  type: Certification
  url: https://www.greenbuttonalliance.org/offerings/certification
- group: other
  title: Green Button Directory Services
  type: Directory
  url: https://www.greenbuttonalliance.org/directory-services
- group: docs
  title: Purchase the Standard (NAESB REQ.21 ESPI)
  type: Specification
  url: https://www.greenbuttonalliance.org/purchase-the-standard
- group: docs
  title: ''
  type: Specification
  url: https://www.naesb.org/espi_standards.asp
- group: start
  title: Green Button CMD Sandbox (unavailable)
  type: Sandbox
  url: https://www.greenbuttonalliance.org/sandbox
- group: build
  title: Green Button DMD Validator
  type: Tools
  url: https://dmdvalidator.greenbuttonalliance.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GreenButtonAlliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/green-button-alliance
- group: company
  title: ''
  type: Blog
  url: https://www.greenbuttonalliance.org/news
- group: other
  title: ''
  type: Membership
  url: https://www.greenbuttonalliance.org/membership-information
- group: operate
  title: ''
  type: ContactUs
  url: https://www.greenbuttonalliance.org/contact-us
- group: other
  title: greenbuttondata.org Archive
  type: Archive
  url: https://archive.greenbuttondata.org/
- group: commercial
  href: https://artifacts.apis.io/green-button-alliance/terms/green-button-alliance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/green-button-alliance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/green-button-alliance/privacy/green-button-alliance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/green-button-alliance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/green-button-alliance/eligibility/green-button-alliance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/green-button-alliance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/green-button-alliance/ai-preferences/green-button-alliance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/green-button-alliance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/green-button-alliance/data-license/green-button-alliance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/green-button-alliance-data-license.yml
created: '2026-07-27'
description: 'The Green Button Alliance (GBA) is the non-profit that stewards, tests and certifies the Green Button standard — the NAESB REQ.21 Energy Services Provider Interface (ESPI) profile for utility customer electricity, natural gas and water usage data, in its Download My Data (DMD) and Connect My Data (CMD) forms. Incorporated in North Carolina and headquartered at PO Box 268, Jamison, Pennsylvania, it was formed after the 2012 White House / U.S. Department of Energy / NIST call to action and is the industry''s only source of Green Button certification (Data Custodian DMD $3,000, CMD $3,200, membership not required), alongside a free public Directory Services listing of utilities, third-party apps and platform providers. GBA sits in the standards-and-certification layer of the United States energy value chain, above the investor-owned utilities and the energy-data platforms (UtilityAPI, Con Edison and Enbridge Gas are sponsor members) that actually move consumer data. Its API posture
  is contracts without a service: three real OpenAPI 3.x definitions - the CMD ESPI resource server, the ApplicationInformation registration resource, and the OpenESPI OAuth 2.0 / OIDC authorization server - are published free under Apache 2.0 on GitHub, but the normative ESPI v4.0 standard itself must be purchased from NAESB, GBA operates no production consumer-data or market-data API of its own, and its ESPI sandbox at sandbox.greenbuttonalliance.org:8443 is offline pending a replacement platform expected 2026Q3. Green Button in the United States is voluntary — there is no federal mandate — with obligation arriving only through state action and, outside the US, Ontario''s O. Reg. 633/21.'
examples:
- key_count: 5
  name: Green Button Alliance Backchannel Subscription Request
  slug: green-button-alliance-backchannel-subscription-request
- key_count: 6
  name: Green Button Alliance Backchannel Subscription Response
  slug: green-button-alliance-backchannel-subscription-response
- key_count: 7
  name: Green Button Alliance Token Response Bulk
  slug: green-button-alliance-token-response-bulk
- key_count: 8
  name: Green Button Alliance Token Response Subscription
  slug: green-button-alliance-token-response-subscription
finops:
- has_sources: true
  method: derived
  name: Green Button Alliance Finops
  primary_unit: certification testing session
  service_category: ''
  slug: green-button-alliance-finops
  template: false
image: https://assets-002.noviams.com/novi-file-uploads/gba/structure/gba-logo-2023-tm-500-1.png
layout: provider
modified: '2026-07-27'
name: Green Button Alliance
nav: Providers
network: true
overview: 'Green Button Alliance publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Application Information API, Authorization API, Batch API, and 6 more. Tagged areas include Energy, United States, Utilities, Electricity, and Gas.


  The Green Button Alliance catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Green Button Alliance''s developer surface includes authentication, code examples, sandbox, support, pricing, signup flow, documentation, and 53 more developer resources.'
plans:
- name: Green Button Alliance Plans Pricing
  plan_count: 3
  slug: green-button-alliance-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Green Button Alliance Rate Limits
  slug: green-button-alliance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Green Button Alliance API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: green-button-alliance-rules
scopes:
- name: Green Button Alliance Scopes
  scope_count: 0
  slug: green-button-alliance-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.11
      facet: regulatory
      mean: 13.2
      score: 33.9
      weight: 0.15
    - against: base
      contribution: -0.8
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.57
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.5
    catalog_earned_first_party: 17.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 47.0
    contract_quality: 60.9
    developer_ergonomics: 52.9
    discoverability: 71.4
    operational_transparency: 21.4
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
  open_source:
    applies: true
    score: 50.0
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 50.0
      derived: 0
      marker_coverage: 50.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/green-button-alliance/green-button-alliance-2026-08-07T165838.png
security:
- kind: authentication
  name: Green Button Alliance Authentication
  slug: green-button-alliance-authentication
  summary_line: http/mutualTLS/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Green Button Alliance Domain Security
  slug: green-button-alliance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Green Button Alliance Vulnerability Disclosure
  slug: green-button-alliance-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Download a Green Button bulk batch
  slug: green-button-alliance-bulk-batch-download
  url: https://artifacts.apis.io/green-button-alliance/skills/green-button-alliance-bulk-batch-download.md
- name: Inspect a Green Button Third Party registration
  slug: green-button-alliance-inspect-third-party-registration
  url: https://artifacts.apis.io/green-button-alliance/skills/green-button-alliance-inspect-third-party-registration.md
- name: Read authorized Green Button usage data
  slug: green-button-alliance-read-authorized-usage
  url: https://artifacts.apis.io/green-button-alliance/skills/green-button-alliance-read-authorized-usage.md
slug: green-button-alliance
tags:
- Energy
- United States
- Utilities
- Electricity
- Gas
- Water
- Smart Metering
- Green Button
- ESPI
- Standards Body
- Certification
- Consumer Energy Data
website: https://www.greenbuttonalliance.org/
---
