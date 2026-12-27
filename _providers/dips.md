---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The DIPS HL7 FHIR R4 API exposes core clinical and administrative data from the DIPS Arena EHR — Patient, Person, RelatedPerson, Practitioner, PractitionerRole, Organization, Location, HealthcareServi
  name: DIPS FHIR R4 API
  slug: dips-fhir-r4-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The Account API from DIPS — 2 operation(s) for account.
  name: DIPS Account API
  phrasing_intents:
  - id: login
    intent: Open the account login page
    question: Where do I go to log in to my DIPS account?
  - id: login-post-usernamepassword
    intent: Log in with username and password
    question: How do I log in to my account using a username and password?
  - id: logout-get
    intent: Open the account logout page
    question: Where is the web page that shows when a user logs out?
  - id: logout
    intent: Log out the current user
    question: How do I log out the user who is currently signed in?
  phrasing_ops: 4
  slug: dips-account-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The Connect API from DIPS — 7 operation(s) for connect.
  name: DIPS Connect API
  phrasing_intents:
  - id: authorize
    intent: Start an OpenID Connect authorization flow
    question: How do I send a user to the login page so they can get an authorization code?
  - id: callback
    intent: Handle the authorization callback
    question: What happens after the user logs in and is redirected back?
  - id: endsession-callback-get
    intent: Handle a GET logout callback
    question: What does the GET callback return after a user logs out?
  - id: endsession-callback-post
    intent: Handle a POST logout callback
    question: Is there a POST form callback for logout?
  - id: endsession
    intent: End a user's session
    question: How do I log a user out of the federation service?
  - id: endsession-post
    intent: End a user's session with a POST body
    question: Can I send the logout request in a POST body?
  - id: revocation
    intent: Revoke an access or refresh token
    question: Can I invalidate a reference access token before it expires?
  - id: token
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 9
  slug: dips-connect-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The Consent API from DIPS — 1 operation(s) for consent.
  name: DIPS Consent API
  phrasing_intents:
  - id: consent-post
    intent: Submit consent to log in
    question: How does a user accept the consent screen and log in?
  - id: consent
    intent: Open the login consent page
    question: Where do I send a user to log in with DIPS?
  phrasing_ops: 2
  slug: dips-consent-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The * API from DIPS — 1 operation(s) for *.
  name: DIPS * API
  phrasing_intents:
  - id: post-wildcard-callbacks
    intent: Enable external IDP integrations
    question: How do I enable external identity provider integrations?
  - id: get-client-resources
    intent: Get the web client resources
    question: Where are the scripts, stylesheets and images for the web client?
  phrasing_ops: 2
  slug: dips-default-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The Home API from DIPS — 1 operation(s) for home.
  name: DIPS Home API
  phrasing_intents:
  - id: error
    intent: Show the error page after a sign-in failure
    question: What happens if a user's sign-in fails and they land on the error page?
  phrasing_ops: 1
  slug: dips-home-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The Login API from DIPS — 1 operation(s) for login.
  name: DIPS Login API
  phrasing_intents:
  - id: resume
    intent: Resume a login flow
    question: How do I continue a login session I left off?
  phrasing_ops: 1
  slug: dips-login-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The Status API from DIPS — 2 operation(s) for status.
  name: DIPS Status API
  phrasing_intents:
  - id: health
    intent: Check the server and its dependencies
    question: Is the server up and all its dependencies healthy?
  - id: get-status-ping
    intent: Ping the server to see if it is alive
    question: Is the server currently alive?
  phrasing_ops: 2
  slug: dips-status-api
- baseURL: https://api.dips.no/dips.oauth
  baseurl_source: declared
  description: The .well Known API from DIPS — 2 operation(s) for .well known.
  name: DIPS .well Known API
  phrasing_intents:
  - id: openid-configuration
    intent: Get OpenID Connect discovery metadata
    question: Where do I find the OpenID Connect discovery document for the DIPS Federation Service?
  - id: getjwks
    intent: Get the federation service's public key set
    question: Where do I get the public keys the federation service signs ID tokens with?
  phrasing_ops: 2
  slug: dips-well-known-api
- baseURL: https://api.dips.no/fhir
  baseurl_source: declared
  description: The User Role API from DIPS — 2 operation(s) for user role.
  name: DIPS User Role API
  phrasing_intents:
  - id: selectuserrole
    intent: Select a user role
    question: How do I switch the role a user is signed in as?
  - id: userroles
    intent: List user roles
    question: Which roles can a user choose from?
  phrasing_ops: 2
  slug: dips-user-role-api
artifact_total: 20
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://dips.developer.azure-api.net/terms
- group: other
  href: https://artifacts.apis.io/dips/overlays/dips-federation-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dips-federation-service-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dips/security/dips-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dips-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dips.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dips.developer.azure-api.net/
- group: docs
  title: ''
  type: Documentation
  url: https://dips.developer.azure-api.net/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://dips.developer.azure-api.net/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://dips.developer.azure-api.net/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://dips.developer.azure-api.net/signup
- group: start
  title: ''
  type: Login
  url: https://dips.developer.azure-api.net/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dips.developer.azure-api.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dips.com/personvern
- group: operate
  title: ''
  type: Support
  url: https://www.dips.com/kontakt
- group: company
  title: ''
  type: Blog
  url: https://www.dips.com/innsikt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DIPSAS
- group: company
  title: ''
  type: Partners
  url: https://dips.developer.azure-api.net/partner
- group: agent
  href: https://artifacts.apis.io/dips/llms/dips-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dips-llms.txt
- group: agent
  href: https://artifacts.apis.io/dips/well-known/dips-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dips-well-known.yml
- group: build
  href: https://artifacts.apis.io/dips/packages/dips-packages.yml
  title: ''
  type: Packages
  url: packages/dips-packages.yml
- group: build
  href: https://artifacts.apis.io/dips/packages/dips-packages.yml
  title: ''
  type: SDKs
  url: packages/dips-packages.yml
- group: design
  href: https://artifacts.apis.io/dips/conventions/dips-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dips-conventions.yml
- group: design
  href: https://artifacts.apis.io/dips/lifecycle/dips-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dips-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/dips/plans/dips-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dips-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dips/rate-limits/dips-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dips-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/dips/sandbox/dips-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dips-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dips/conformance/dips-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dips-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dips/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dips/data-model/dips-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dips-data-model.yml
- group: other
  href: https://artifacts.apis.io/dips/privacy/dips-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dips-privacy-policy.yml
created: '2026-09-02'
description: DIPS AS is Norway's largest supplier of electronic health record (EHR) systems to hospitals, in operation since 1987 and headquartered in Bodø. Its DIPS Arena EHR is built on the openEHR reference model and exposes standardised HL7 FHIR R4 and openEHR REST interfaces. Through Open DIPS — a public developer portal and synthetic-data sandbox at dips.developer.azure-api.net — DIPS publishes an OpenID Connect provider (DIPS Federation Service), a FHIR Patient API and a SMART on FHIR launch surface, backed by a public FHIR R4 Implementation Guide and an openEHR archetype repository on GitHub.
finops:
- has_sources: true
  method: derived
  name: DIPS Finops
  primary_unit: ''
  service_category: ''
  slug: dips-finops
  template: true
image: https://dips.developer.azure-api.net/content/Dips_symbol.png
layout: provider
modified: '2026-09-02'
name: DIPS
nav: Providers
network: true
overview: 'DIPS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Connect API, Consent API, and 7 more. Tagged areas include Company, Healthcare, Electronic Health Records, Health IT, and FHIR.


  The DIPS catalog on APIs.io includes 1 Spectral governance ruleset.


  DIPS''s developer surface includes pricing, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 22 more developer resources.'
plans:
- name: DIPS Plans Pricing
  plan_count: 1
  slug: dips-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: DIPS Rate Limits
  slug: dips-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: DIPS API Rules
  rule_count: 54
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 4
  slug: dips-rules
scopes:
- name: DIPS Scopes
  scope_count: 49
  slug: dips-scopes
  summary_line: 49 scopes
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.56
      facet: regulatory
      mean: 12.1
      score: 42.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.13
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 45.8
    developer_ergonomics: 71.5
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 52.1
  provenance:
    conformance: first-party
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
    regime: Health
    regime_id: health
    score: 42.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dips/dips-2026-10-11T103808.png
security:
- kind: authentication
  name: DIPS Authentication
  slug: dips-authentication
  summary_line: apiKey/openIdConnect · 3 schemes
- kind: domain-security
  name: DIPS Domain Security
  slug: dips-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: dips-authenticate-and-select-role
  slug: dips-authenticate-and-select-role
  url: https://artifacts.apis.io/dips/skills/dips-authenticate-and-select-role.md
- name: dips-check-service-health
  slug: dips-check-service-health
  url: https://artifacts.apis.io/dips/skills/dips-check-service-health.md
- name: dips-read-patient-fhir
  slug: dips-read-patient-fhir
  url: https://artifacts.apis.io/dips/skills/dips-read-patient-fhir.md
slug: dips
tags:
- Company
- Healthcare
- Electronic Health Records
- Health IT
- FHIR
- openEHR
- Interoperability
- Identity
- OpenID Connect
- Norway
- Hospitals
- SMART on FHIR
website: https://www.dips.com/
---
