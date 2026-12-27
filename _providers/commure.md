---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api-{tenant-id}.developer.commure.com
  baseurl_source: declared
  description: The auth API from Commure — 6 operation(s) for auth.
  name: Commure Auth API
  phrasing_intents:
  - id: authorizationEndpoint
    intent: Start the SMART app launch login
    question: How do I send a clinician to the EHR login page?
  - id: tokenEndpoint
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: publicKeys
    intent: Get the JWKS for ID token verification
    question: Where do I get the public keys to verify ID tokens?
  - id: openIDConnectProviderMetadata
    intent: Get OpenID Connect discovery metadata
    question: What OpenID Connect configuration does the auth server publish?
  - id: userInfo
    intent: Get claims about the logged-in user
    question: What claims does the auth server return about the signed-in user?
  - id: logout
    intent: Log out the current user
    question: How do I log a user out of the EHR?
  phrasing_ops: 6
  slug: commure-auth-api
- baseURL: https://api-{tenant-id}.developer.commure.com
  baseurl_source: declared
  description: The FHIR API from Commure — 49 operation(s) for fhir.
  name: Commure FHIR API
  phrasing_intents:
  - id: getVersionHistoryResource
    intent: List all versions of a resource
    question: How do I see every version of a patient or order resource?
  - id: getSpecificVersionResource
    intent: Get one version of a resource
    question: Can I fetch a specific earlier version of a resource by its version id?
  - id: getResource
    intent: Get a resource
    question: How do I read the current version of a patient or order resource?
  - id: updateResource
    intent: Update a resource
    question: How do I update a patient's phone number or an order's status?
  - id: deleteResource
    intent: Delete a resource
    question: How do I delete a patient record or an order?
  - id: applyFHIRPatchSTU3Resources
    intent: Apply a FHIR patch to a resource
    question: How do I patch an STU3 resource with a FHIR patch?
  - id: applyJSONPatchAsExtendedOperation
    intent: Apply a JSON patch to a resource
    question: How do I apply a JSON patch to an order or patient record?
  - id: validateResource
    intent: Validate a resource
    question: How do I check that a patient record would be valid before saving it?
  phrasing_ops: 53
  slug: commure-fhir-api
artifact_total: 16
collections:
- collection_type: open
  name: Commure FHIR API
  slug: open-commure-fhir
common:
- group: other
  href: https://artifacts.apis.io/commure/capabilities/commure-capability-edges.yml
  title: Commure Business Capability Map
  type: CapabilityMap
  url: capabilities/commure-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.commure.com/
- group: other
  title: ''
  type: Company
  url: https://www.commure.com/company
- group: docs
  title: ''
  type: APIReference
  url: https://www.postman.com/commure/commure/documentation/vp76tv7/commure-fhir-api
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/commure/commure/
- group: docs
  href: https://artifacts.apis.io/commure/openapi/_original/commure-fhir-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/commure-fhir-openapi.yml
- group: auth
  href: https://artifacts.apis.io/commure/authentication/commure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commure-authentication.yml
- group: auth
  href: https://artifacts.apis.io/commure/scopes/commure-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/commure-scopes.yml
- group: design
  href: https://artifacts.apis.io/commure/conventions/commure-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commure-conventions.yml
- group: design
  href: https://artifacts.apis.io/commure/conventions/commure-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/commure-conventions.yml
- group: design
  href: https://artifacts.apis.io/commure/errors/commure-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commure-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commure/data-model/commure-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commure-data-model.yml
- group: design
  href: https://artifacts.apis.io/commure/conformance/commure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commure-conformance.yml
- group: design
  href: https://artifacts.apis.io/commure/lifecycle/commure-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commure-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/commure/lifecycle/commure-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/commure-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.commure.com
- group: agent
  href: https://artifacts.apis.io/commure/well-known/commure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commure-well-known.yml
- group: auth
  href: https://artifacts.apis.io/commure/security/commure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commure-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.commure.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.commure.com/trust-center
- group: agent
  href: https://artifacts.apis.io/commure/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/commure/overlays/commure-fhir-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commure-fhir-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/commure/llms/commure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commure-llms.txt
- group: build
  href: https://artifacts.apis.io/commure/packages/commure-packages.yml
  title: ''
  type: Packages
  url: packages/commure-packages.yml
- group: design
  href: https://artifacts.apis.io/commure/components/commure-components.yml
  title: ''
  type: Components
  url: components/commure-components.yml
- group: agent
  href: https://artifacts.apis.io/commure/mcp/commure-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/commure-mcp.yml
- group: start
  href: https://artifacts.apis.io/commure/sandbox/commure-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/commure-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/commure/plans/commure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commure-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/commure/rate-limits/commure-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commure-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.commure.com/pricing
- group: other
  title: ''
  type: Resources
  url: https://www.commure.com/resources
- group: company
  title: ''
  type: Careers
  url: https://www.commure.com/careers
- group: other
  title: ''
  type: Events
  url: https://www.commure.com/events
- group: design
  title: ''
  type: RealWorldTesting
  url: https://www.commure.com/real-world-testing
- group: start
  title: ''
  type: SignUp
  url: https://accounts.commure.com/signin/register
- group: start
  title: ''
  type: Login
  url: https://accounts.commure.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.commure.com/blog
- group: company
  title: ''
  type: News
  url: https://www.commure.com/news
- group: company
  title: ''
  type: Partners
  url: https://www.commure.com/partners
- group: operate
  title: ''
  type: Support
  url: https://www.commure.com/contact
- group: other
  title: ''
  type: Customers
  url: https://www.commure.com/customers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.commure.com/legal/general-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commure.com/legal/privacy-policy
- group: commercial
  title: ''
  type: DeveloperUserAgreement
  url: https://www.commure.com/legal/developer-user-agreement
- group: commercial
  title: ''
  type: BusinessAssociateAgreement
  url: https://www.commure.com/legal/business-associate-agreement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commure
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commure
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/commure_stock/
created: '2026-07-24'
description: Commure is a San Francisco-based AI-native healthcare technology company that operates an integrated clinical and operational platform for United States health systems following its 2023 combination with Athelas. Its products span Ambient AI clinical documentation (Scribe/Dictation), end-to-end Revenue Cycle Management (RCM), Call Center Agents, referral Orchestrator, patient Engage coordination, Commure Pro clinical intelligence, Strongline staff-safety alerting, and Athelas Home point-of-care diagnostics, integrating with 60+ EHRs across 130+ health systems processing over $25B in annual claims. Commure launched a FHIR-native open developer platform in 2020; that public developer portal (developer.commure.com) and its tenant API hosts (api-{tenant-id}.developer.commure.com) no longer resolve, and today the API surface is a gated, partner-only offering governed by a Developer User Agreement (Sandbox Environment + Developer Services). The one surviving first-party machine-readable
  contract is Commure's public Postman workspace, which publishes a 59-request "Commure FHIR API" collection covering the HL7 FHIR RESTful, terminology and Bulk Data operations plus the OpenID Connect / SMART App Launch authentication endpoints, alongside five clinical-scenario collections. Home market is the United States.
finops:
- has_sources: true
  method: derived
  name: Commure Finops
  primary_unit: ''
  service_category: ''
  slug: commure-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-09-16'
name: Commure
nav: Providers
network: true
overview: 'Commure publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Auth API and FHIR API. Tagged areas include Healthcare, United States, Clinical AI, Ambient AI, and Revenue Cycle Management.


  The Commure catalog on APIs.io includes 1 Spectral governance ruleset.


  Commure''s developer surface includes API reference, authentication, sandbox, pricing, signup flow, engineering blog, product news, and 41 more developer resources.'
plans:
- name: Commure Plans Pricing
  plan_count: 0
  slug: commure-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Commure Rate Limits
  slug: commure-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Commure API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 5
  slug: commure-rules
scopes:
- name: Commure Scopes
  scope_count: 5
  slug: commure-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.99
      facet: regulatory
      mean: 12.1
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.03
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 33.1
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 47.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/commure/commure-2026-07-25T210143.png
security:
- kind: authentication
  name: Commure Authentication
  slug: commure-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Commure Domain Security
  slug: commure-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Commure Trust Center
  slug: commure-trust-center
  summary_line: SOC 2 Type II, HIPAA, HITECH Act, CCPA
skill_count: 5
skills:
- name: Authenticate against the Commure FHIR API (SMART on FHIR / OIDC)
  slug: commure-authenticate-smart-on-fhir
  url: https://artifacts.apis.io/commure/skills/commure-authenticate-smart-on-fhir.md
- name: Build a patient chart from the Commure FHIR API
  slug: commure-build-a-patient-chart
  url: https://artifacts.apis.io/commure/skills/commure-build-a-patient-chart.md
- name: Run a FHIR bulk export and resolve codes with Commure terminology services
  slug: commure-bulk-export-and-terminology
  url: https://artifacts.apis.io/commure/skills/commure-bulk-export-and-terminology.md
- name: Track an inpatient medication order from prescription to administration
  slug: commure-inpatient-medication-workflow
  url: https://artifacts.apis.io/commure/skills/commure-inpatient-medication-workflow.md
- name: Schedule and run a telehealth visit on Commure
  slug: commure-schedule-a-telehealth-visit
  url: https://artifacts.apis.io/commure/skills/commure-schedule-a-telehealth-visit.md
slug: commure
tags:
- Healthcare
- United States
- Clinical AI
- Ambient AI
- Revenue Cycle Management
- FHIR
- SMART on FHIR
- Interoperability
- Electronic Health Records
- Remote Monitoring
- Health System
- Terminology Services
website: https://www.commure.com/
---
