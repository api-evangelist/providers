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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Artera's outbound SMS API, marketed to health systems and Artera Marketplace vendors as the SendMessage API. It sends real-time text messages to patients from the health system's trusted Artera number
  name: Artera Messaging API (MAPI)
  slug: artera-messaging-api-mapi
- description: A Marketplace-vendor API that attaches custom partner content to a patient's upcoming or past appointment or encounter, including post-discharge content. Vendors call Artera with Appointment and/or En
  name: Artera Extended Data API
  slug: artera-extended-data-api
artifact_total: 10
asyncapis:
- description: ''
  name: Artera Webhooks
  slug: artera-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/artera/finops/artera-finops.yml
  title: ''
  type: FinOps
  url: finops/artera-finops.yml
- group: auth
  href: https://artifacts.apis.io/artera/security/artera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/artera-trust-center.yml
- group: other
  href: https://artifacts.apis.io/artera/hosts/artera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artera-hosts.yml
- group: other
  href: https://artifacts.apis.io/artera/vendors/artera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artera-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://artera.io/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://artera.io/leadership/zach-wood/
- group: company
  title: ''
  type: Website
  url: https://artera.io/
- group: company
  title: ''
  type: Blog
  url: https://artera.io/blog/
- group: build
  title: ''
  type: Integrations
  url: https://artera.io/integrations/
- group: operate
  title: ''
  type: Support
  url: https://artera.io/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://artera.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://artera.io/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://safebase.artera.io/
- group: auth
  title: ''
  type: Compliance
  url: https://artera.io/trust-center/
- group: auth
  title: ''
  type: Security
  url: https://artera.io/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/artera/security/artera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/artera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/artera/security/artera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artera-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.artera.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.artera.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.artera.io/docs/0dbfeef0-de7e-4dee-8435-09c5cffd7ed1/specification
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledge.artera.io/en_US/get-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.wellapp.com/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.artera.io/
- group: operate
  href: https://artifacts.apis.io/artera/changelog/artera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/artera-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://knowledge.artera.io/en_US/release-notes/2026-releases
- group: operate
  href: https://artifacts.apis.io/artera/lifecycle/artera-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/artera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/artera/lifecycle/artera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artera-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/artera/authentication/artera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artera-authentication.yml
- group: design
  href: https://artifacts.apis.io/artera/conventions/artera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artera-conventions.yml
- group: design
  href: https://artifacts.apis.io/artera/errors/artera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artera/asyncapi/artera-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/artera-webhooks.yml
- group: design
  href: https://artifacts.apis.io/artera/conformance/artera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artera-conformance.yml
- group: start
  href: https://artifacts.apis.io/artera/sandbox/artera-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/artera-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/artera/plans/artera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/artera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/artera/rate-limits/artera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/artera-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/artera/llms/artera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artera-llms.txt
- group: start
  title: ''
  type: SignUp
  url: https://artera.io/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.wellapp.com/login
- group: docs
  title: ''
  type: TechnicalSpecifications
  url: https://knowledge.artera.io/en_US/technical-specifications/1239793-technical-specifications
- group: commercial
  href: https://artifacts.apis.io/artera/terms/artera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/artera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/artera/privacy/artera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/artera/compliance/artera-compliance.yml
  title: ''
  type: Attestations
  url: compliance/artera-compliance.yml
- group: other
  href: https://artifacts.apis.io/artera/eligibility/artera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/artera-eligibility.yml
coverage:
  checked: '2026-12-12'
  detail: Artera runs a real API program — a Messaging API (MAPI) and an Extended Data API, both named in its public knowledge base and monitored as "SendMessage API" on its status page — but every specification sits behind account registration at apidocs.artera.io, whose own TLS certificate expired 2026-01-27, so the documented portal link fails certificate validation and only resolves over plain http to an SPA that returns the same HTML shell for /openapi.json as for every other path.
  evidence:
  - status: 0
    url: https://apidocs.artera.io/docs/0dbfeef0-de7e-4dee-8435-09c5cffd7ed1/specification
  - status: 200
    url: https://apidocs.artera.app/openapi.json
  - status: 404
    url: https://api.artera.io/openapi.json
  - status: 200
    url: https://api.artera.io/health
  - status: 200
    url: https://knowledge.artera.io/en_US/use-cases-and-add-ons/messaging-api-mapi
  reason: partner-login
  state: gated
created: '2026-07-17'
description: Artera is a healthcare technology company providing an AI-powered patient communication and engagement platform used by hospitals, health systems, and medical practices to unify how they reach and care for patients. The platform orchestrates SMS, voice, email, and chat across the patient journey — appointment scheduling and reminders, patient intake, payments, referral management, care-gap closure, prescription refills, multilingual engagement, and after-hours call routing and triage — increasingly through agentic AI. Artera connects to the EHR and patient-facing vendors via API, FHIR, and HL7v2 integrations with major systems including Epic, Oracle Health, MEDITECH, athenahealth, eClinicalWorks, Veradigm, NextGen, Greenway, ModMed, AdvancedMD, and Netsmart. The company maintains a strong security and compliance posture (SOC 2 Type 2, HITRUST, ISO 27001/27017/27018/27701, FedRAMP, HIPAA). It was surfaced as a Techstars portfolio company and added to the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Artera Finops
  primary_unit: ''
  service_category: ''
  slug: artera-finops
  template: true
image: https://artera.io/wp-content/uploads/2024/03/cropped-favicon-300x300.png
layout: provider
modified: '2026-07-18'
name: Artera
nav: Providers
network: true
overview: 'Artera is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Communication, Patient Engagement, and Health IT.


  The Artera catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Artera''s developer surface includes engineering blog, support, documentation, API reference, getting-started guide, changelog, release notes, and 36 more developer resources.'
plans:
- name: Artera Plans Pricing
  plan_count: 0
  slug: artera-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Artera Rate Limits
  slug: artera-rate-limits
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 12.1
      score: 29.1
      weight: 0.15
    base: 46.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.34
  coverage:
    artifact_dirs: 34
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 76.8
    operational_transparency: 52.4
  previous_composite: 49.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artera/artera-2026-07-25T201322.png
security:
- kind: authentication
  name: Artera Authentication
  slug: artera-authentication
  summary_line: oauth2/apiKey/saml2 · 3 schemes
- kind: domain-security
  name: Artera Domain Security
  slug: artera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Artera Vulnerability Disclosure
  slug: artera-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Artera Trust Center
  slug: artera-trust-center
  summary_line: SOC 2 Type 2, HITRUST, ISO 27001, ISO 27017, ISO 27018, ISO 27701, FedRAMP
slug: artera
tags:
- Company
- Healthcare
- Patient Communication
- Patient Engagement
- Health IT
- EHR Integration
- FHIR
- AI Agents
website: https://artera.io/
---
