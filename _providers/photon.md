---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Photon Health Agentic Access
  operation_count: 8
  slug: photon-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: Photon's current GraphQL API (rebuilt October-November 2026, production available November 13, 2026). Every call is a POST with a bearer token to one endpoint; the patient, prescription and order muta
  name: Photon Network GraphQL API
  slug: photon-network-api
- description: Hosted remote MCP server (Streamable HTTP, OAuth with CIMD client identity) exposing patient, prescription, order, orders and organizations tools so ChatGPT, Claude or a custom agent can draft, review
  name: Photon MCP Server
  slug: photon-mcp
- description: Legacy documentation set at docs.photon.health, predating the 2026 Photon Network rebuild. Photon's native GraphQL Clinical API for managing patients, prescriptions, orders, pharmacies, the treatment/
  name: Photon Clinical API
  slug: photon-clinical-api
- description: 'Photon''s GraphQL Patient Benefits API for managing patient benefits and enabling pharmacy benefit checks (coverage options, copay, and formulary) during the prescribing workflow. Served over the same '
  name: Photon Patient Benefits API
  slug: photon-patient-benefits-api
- baseURL: https://photonhealth.com
  baseurl_source: declared
  conformant_ops: 0
  description: Machine-readable discovery resources for agents and integrations.
  name: Photon Agent discovery API
  phrasing_intents:
  - id: getOpenApiSpec
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for this API?
  - id: getWellKnownOpenApiSpec
    intent: Get the OpenAPI document from the well-known path
    question: Is there a .well-known path for the API spec?
  - id: getApiCatalog
    intent: Get the API catalog linkset
    question: Where is the API catalog linkset?
  phrasing_ops: 3
  slug: photon-agent-discovery-api
- baseURL: https://photonhealth.com
  baseurl_source: declared
  description: First-party endpoint for adding newsletter signups to Ghost Members.
  name: Photon Newsletter API
  phrasing_intents:
  - id: createNewsletterSignup
    intent: Sign up for the Photon newsletter
    question: How do I add a new subscriber to the Photon newsletter?
  phrasing_ops: 1
  slug: photon-newsletter-api
- baseURL: https://photonhealth.com
  baseurl_source: declared
  conformant_ops: 0
  description: First-party onboarding endpoints for prescriber, developer, clinic, enterprise, platform, and other paths.
  name: Photon Onboarding API
  phrasing_intents:
  - id: getOnboardingSchema
    intent: Get onboarding paths and steps
    question: What onboarding paths and steps does the onboarding schema define?
  - id: createOrResumeOnboardingSession
    intent: Start or resume an onboarding session
    question: How do I start a new onboarding session for a lead?
  - id: saveOnboardingStep
    intent: Save or advance an onboarding step
    question: How do I save answers for one step of onboarding?
  - id: submitOnboardingSession
    intent: Submit a completed onboarding session
    question: How do I submit a completed onboarding session?
  phrasing_ops: 4
  slug: photon-onboarding-api
- baseURL: https://api.photon.health
  baseurl_source: declared
  description: The Graph QL API from Photon, for graph ql.
  name: Photon Graph QL API
  slug: photon-graph-ql-api
artifact_total: 37
asyncapis:
- description: ''
  name: Photon Order Events Webhooks
  slug: photon-order-events-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/photon/finops/photon-finops.yml
  title: ''
  type: FinOps
  url: finops/photon-finops.yml
- group: design
  href: https://artifacts.apis.io/photon/rules/photon-rules.yml
  title: ''
  type: Spectral
  url: rules/photon-rules.yml
- group: design
  href: https://artifacts.apis.io/photon/json-ld/photon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/photon-context.jsonld
- group: design
  href: https://artifacts.apis.io/photon/vocabulary/photon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/photon-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/photon/changelog/photon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/photon-changelog.yml
- group: auth
  href: https://artifacts.apis.io/photon/security/photon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/photon-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/photon/lifecycle/photon-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/photon-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/photon/hosts/photon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/photon-hosts.yml
- group: other
  href: https://artifacts.apis.io/photon/vendors/photon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/photon-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://photonhealth.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://photonhealth.com/docs/changelog
- group: agent
  href: https://artifacts.apis.io/photon/skills/photon-developer-sandbox-onboarding.md
  title: ''
  type: AgentSkill
  url: skills/photon-developer-sandbox-onboarding.md
- group: auth
  href: https://artifacts.apis.io/photon/security/photon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photonhealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.photon.health/
- group: docs
  title: ''
  type: Documentation
  url: https://photonhealth.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://photonhealth.com/docs/network/graphql
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.photon.health/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.photon.health/docs/authentication
- group: start
  title: ''
  type: SignUp
  url: https://photonhealth.com/onboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Photon-Health
- group: operate
  title: ''
  type: StatusPage
  url: https://status.photon.health
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.photon.health
- group: company
  title: ''
  type: Blog
  url: https://photonhealth.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://photonhealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://photonhealth.com/terms
- group: auth
  href: https://artifacts.apis.io/photon/authentication/photon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photon-authentication.yml
- group: auth
  href: https://artifacts.apis.io/photon/scopes/photon-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/photon-scopes.yml
- group: build
  href: https://artifacts.apis.io/photon/packages/photon-packages.yml
  title: ''
  type: Packages
  url: packages/photon-packages.yml
- group: build
  href: https://artifacts.apis.io/photon/packages/photon-packages.yml
  title: ''
  type: SDKs
  url: packages/photon-packages.yml
- group: agent
  href: https://artifacts.apis.io/photon/well-known/photon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photon-well-known.yml
- group: agent
  href: https://artifacts.apis.io/photon/mcp/photon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/photon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/photon/llms/photon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photon-llms.txt
- group: design
  href: https://artifacts.apis.io/photon/conformance/photon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photon-conformance.yml
- group: design
  href: https://artifacts.apis.io/photon/errors/photon-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/photon-error-codes.yml
- group: design
  href: https://artifacts.apis.io/photon/lifecycle/photon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/photon-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/photon/sandbox/photon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/photon-sandbox.yml
- group: design
  href: https://artifacts.apis.io/photon/conventions/photon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/photon-conventions.yml
- group: design
  href: https://artifacts.apis.io/photon/components/photon-components.yml
  title: ''
  type: Components
  url: components/photon-components.yml
- group: design
  href: https://artifacts.apis.io/photon/data-model/photon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/photon-data-model.yml
- group: design
  href: https://artifacts.apis.io/photon/asyncapi/photon-order-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/photon-order-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/photon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/photon/openapi/_original/photon-website-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/photon-website-api-openapi.json
- group: other
  href: https://artifacts.apis.io/photon/overlays/photon-website-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/photon-website-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/photon/well-known/photon-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/photon-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/photon/agentic-access/photon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/photon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/photon/security/photon-trust-center.yml
  title: ''
  type: Compliance
  url: security/photon-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/photon/plans/photon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photon-plans-pricing.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@photon.health
- group: start
  title: ''
  type: Login
  url: https://app.photon.health/login
- group: operate
  title: ''
  type: FAQ
  url: https://photonhealth.com/faq
- group: agent
  href: https://artifacts.apis.io/photon/llms/photon-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photon-docs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/photon/terms/photon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/photon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/photon/privacy/photon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/photon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/photon/eligibility/photon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/photon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/photon/ai-preferences/photon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/photon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/photon/data-license/photon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/photon-data-license.yml
created: '2026-07-24'
description: 'Photon Health is a United States prescription-infrastructure and e-prescribing platform that sits between the prescribe and fill moments, letting digital-health companies, EHRs and prescribers embed prescribing, pharmacy choice and fulfillment tracking. In October-November 2026 Photon rebuilt its developer surface around the Photon Network: a GraphQL API at network.photon.health/graphql (sandbox: network.neutron.health) with patient, prescription and order mutations plus me and orders queries, a hosted remote MCP server at ai.photon.health (sandbox ai.neutron.health) that lets ChatGPT, Claude or a custom agent draft, review and send prescriptions, signed CloudEvents order webhooks, and the Prescribe app with deep links, iframe, React and JavaScript embeds. Access uses Auth0 OAuth2 (client-credentials machine tokens that cannot sign, and PKCE user tokens for prescribers). The older Clinical API and Patient Benefits API remain documented at docs.photon.health, and Photon Elements
  is scheduled for deprecation on January 1, 2027.'
finops:
- has_sources: true
  method: derived
  name: Photon Health Finops
  primary_unit: orders
  service_category: ''
  slug: photon-finops
  template: false
graphqls:
- description: GraphQL schema for the [Photon Health](https://www.photon.health) Clinical API — a modern
  name: Photon Health GraphQL API
  slug: photon-health-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Answers
  property_count: 0
  slug: photon-answers
- name: Attribution
  property_count: 5
  slug: photon-attribution
- name: GraphQLRequest
  property_count: 3
  slug: photon-graph-qlrequest
- name: GraphQLResponse
  property_count: 2
  slug: photon-graph-qlresponse
- name: NewsletterSignupEnvelope
  property_count: 1
  slug: photon-newsletter-signup-envelope
- name: NewsletterSignupRequest
  property_count: 2
  slug: photon-newsletter-signup-request
- name: OnboardingSchema
  property_count: 4
  slug: photon-onboarding-schema
- name: OnboardingSession
  property_count: 20
  slug: photon-onboarding-session
- name: ProvisioningResult
  property_count: 3
  slug: photon-provisioning-result
- name: SaveStepRequest
  property_count: 6
  slug: photon-save-step-request
- name: SubmitRequest
  property_count: 4
  slug: photon-submit-request
jsonld:
- class_count: 24
  name: Photon Context
  property_count: 83
  slug: photon-context
layout: provider
mcp_servers:
- description: Photon hosts a remote MCP server (Streamable HTTP) for drafting, reviewing and sending prescriptions from ChatGPT, Claude or a custom agent. Neutron (sandbox) at ai.neutron.health accepts any compatib
  name: Photon MCP server
  slug: photon-mcp-server
modified: '2026-12-06'
name: Photon Health
nav: Providers
network: true
overview: 'Photon Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Photon Agent discovery API, Photon Newsletter API, Photon Onboarding API, and 5 more. Tagged areas include Healthcare, United States, e-Prescribing, Pharmacy, and Prescription Routing.


  The Photon Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Photon Health''s developer surface includes changelog, pricing, documentation, API reference, getting-started guide, authentication, signup flow, and 50 more developer resources.'
plans:
- name: Photon Health Plans Pricing
  plan_count: 5
  slug: photon-plans-pricing
- name: Photon Health Price Estimates
  plan_count: 0
  slug: photon-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Photon Health Rate Limits
  slug: photon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Photon Health API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 1
  slug: photon-rules
scopes:
- name: Photon Health Scopes
  scope_count: 6
  slug: photon-scopes
  summary_line: 6 scopes
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 12.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.04
  coverage:
    artifact_dirs: 47
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 35.6
    contract_quality: 81.1
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 72.0
  provenance:
    agentic_access: first-party
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/photon/photon-2026-08-17T081212.png
security:
- kind: authentication
  name: Photon Health Authentication
  slug: photon-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Photon Health Domain Security
  slug: photon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Photon Health Trust Center
  slug: photon-trust-center
  summary_line: 'SOC 2 (claimed) – evidence: https://photonhealth.com/faq, HIPAA (claimed) – evidence: https://photonhealth.com/faq'
skill_count: 4
skills:
- name: run-a-patient-benefit-check
  slug: photon-benefit-check
  url: https://artifacts.apis.io/photon/skills/photon-benefit-check.md
- name: onboard-to-the-photon-developer-sandbox
  slug: photon-developer-sandbox-onboarding
  url: https://artifacts.apis.io/photon/skills/photon-developer-sandbox-onboarding.md
- name: subscribe-to-photon-order-events
  slug: photon-order-events-webhooks
  url: https://artifacts.apis.io/photon/skills/photon-order-events-webhooks.md
- name: sync-a-patient-into-photon
  slug: photon-sync-patient
  url: https://artifacts.apis.io/photon/skills/photon-sync-patient.md
slug: photon
tags:
- Healthcare
- United States
- e-Prescribing
- Pharmacy
- Prescription Routing
- GraphQL
- Clinical API
- Digital Health
- Benefit Check
- OAuth
- Authentication
website: https://photonhealth.com/
---
