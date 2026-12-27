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
    idempotency: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Version 1 of the LetsGetChecked Orders API. Create a pre-activated test-kit order against a client-supplied order identifier (PUT is documented as idempotent), query order status from dispatch through
  name: LetsGetChecked Orders API (Version 1)
  slug: orders-api-v1
- description: Version 2 of the LetsGetChecked Orders API, documented September 2023. Adds an order-item model with per-item identifiers and statuses, a PATCH endpoint for cancelling an order item up to the KitArriv
  name: LetsGetChecked Orders API (Version 2)
  slug: orders-api-v2
- description: Read laboratory results for test kits processed by the LetsGetChecked lab. Retrieve a full result set for a barcode (with optional alpha code), fetch just the result status, or pull the raw lab result
  name: LetsGetChecked Results API
  slug: results-api
- description: Retrieve and download the results letters LetsGetChecked generates for patients and for a patient's Primary Care Provider. List outreach notifications for a client program with date filtering and X-Co
  name: LetsGetChecked Outreach API
  slug: outreach-api
- description: Event-driven webhook notifications delivered by POST to client-supplied endpoints whenever an order, result or outreach resource changes. Payloads carry a resource identifier, a callback URL back into
  name: LetsGetChecked API Notifications (Webhooks)
  slug: api-notifications
artifact_total: 10
asyncapis:
- description: ''
  name: Letsgetchecked Notifications Webhooks
  slug: letsgetchecked-notifications-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.letsgetchecked.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.letsgetchecked.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.letsgetchecked.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.letsgetchecked.com/documentation/API%20Reference/Getting%20Started/api-operations/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.letsgetchecked.com/documentation/API%20Reference/Getting%20Started/integration-process/
- group: operate
  title: ''
  type: Support
  url: https://help.letsgetchecked.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.letsgetchecked.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.letsgetchecked.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LetsGetChecked
- group: start
  title: ''
  type: SignUp
  url: https://www.letsgetchecked.com/register/
- group: start
  title: ''
  type: Login
  url: https://halo.letsgetchecked.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.letsgetchecked.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.letsgetchecked.com/privacy-policy/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.letsgetchecked.com/contact-us/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.letsgetchecked.com/documentation/release-notes/release_notes/
- group: operate
  href: https://artifacts.apis.io/letsgetchecked/changelog/letsgetchecked-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/letsgetchecked-changelog.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/vocabulary/letsgetchecked-glossary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/letsgetchecked-glossary.yml
- group: auth
  href: https://artifacts.apis.io/letsgetchecked/authentication/letsgetchecked-authentication.yml
  title: ''
  type: Authentication
  url: authentication/letsgetchecked-authentication.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/conventions/letsgetchecked-conventions.yml
  title: ''
  type: Conventions
  url: conventions/letsgetchecked-conventions.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/conventions/letsgetchecked-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/letsgetchecked-conventions.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/errors/letsgetchecked-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/letsgetchecked-problem-types.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/lifecycle/letsgetchecked-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/letsgetchecked-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/conformance/letsgetchecked-conformance.yml
  title: ''
  type: Conformance
  url: conformance/letsgetchecked-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.letsgetchecked.com/
- group: auth
  href: https://artifacts.apis.io/letsgetchecked/security/letsgetchecked-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/letsgetchecked-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/letsgetchecked/security/letsgetchecked-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/letsgetchecked-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.letsgetchecked.com/security.txt
- group: auth
  href: https://artifacts.apis.io/letsgetchecked/well-known/letsgetchecked-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/letsgetchecked-security.txt
- group: agent
  href: https://artifacts.apis.io/letsgetchecked/well-known/letsgetchecked-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/letsgetchecked-well-known.yml
- group: auth
  href: https://artifacts.apis.io/letsgetchecked/security/letsgetchecked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letsgetchecked-domain-security.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/asyncapi/letsgetchecked-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/letsgetchecked-notifications-webhooks.yml
- group: start
  href: https://artifacts.apis.io/letsgetchecked/sandbox/letsgetchecked-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/letsgetchecked-sandbox.yml
- group: design
  href: https://artifacts.apis.io/letsgetchecked/data-model/letsgetchecked-data-model.yml
  title: ''
  type: DataModel
  url: data-model/letsgetchecked-data-model.yml
- group: agent
  href: https://artifacts.apis.io/letsgetchecked/llms/letsgetchecked-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/letsgetchecked-llms.txt
- group: commercial
  href: https://artifacts.apis.io/letsgetchecked/terms/letsgetchecked-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/letsgetchecked-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/letsgetchecked/privacy/letsgetchecked-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/letsgetchecked-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/letsgetchecked/compliance/letsgetchecked-compliance.yml
  title: ''
  type: Attestations
  url: compliance/letsgetchecked-compliance.yml
- group: other
  href: https://artifacts.apis.io/letsgetchecked/eligibility/letsgetchecked-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/letsgetchecked-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/letsgetchecked/ai-preferences/letsgetchecked-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/letsgetchecked-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/letsgetchecked/data-license/letsgetchecked-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/letsgetchecked-data-license.yml
created: '2026-08-04'
description: 'LetsGetChecked (operating as LetsGetChecked powered by FuzeHealth) is an Irish-American virtual care company that runs an end-to-end diagnostics and care platform: it manufactures at-home sample-collection kits, operates its own CLIA-accredited laboratories in the United States and Europe, and layers telehealth consultations, clinical review and affiliate-pharmacy prescription delivery on top of the results. Its Halo platform is a purpose-built EMR that exposes B2B REST APIs — the Orders API (v1 and v2), the Results API and the Outreach API — plus event-driven webhook notifications, so employers, health plans, providers, public-sector programs and life-sciences partners can order pre-activated test kits, track kit fulfillment, and retrieve laboratory results in JSON, HL7 or PDF form inside their own systems.'
image: https://images.ctfassets.net/lnbo4srla2av/7bEYT5tJiJCJ62SSjGaWa7/3d7fba1af10b361826b727f988132700/og-image_1200x630.png
layout: provider
modified: '2026-08-04'
name: LetsGetChecked
nav: Providers
network: true
overview: 'LetsGetChecked is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Diagnostics, and Laboratory.


  The LetsGetChecked catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  LetsGetChecked''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 33 more developer resources.'
random_paper: 31
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 12.1
      score: 30.9
      weight: 0.15
    base: 47.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 40.0
    catalog_earned_first_party: 5.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 33.3
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 62.5
    operational_transparency: 31.0
  previous_composite: 50.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/letsgetchecked/letsgetchecked-2026-08-07T171554.png
security:
- kind: authentication
  name: LetsGetChecked Authentication
  slug: letsgetchecked-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: LetsGetChecked Domain Security
  slug: letsgetchecked-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LetsGetChecked Vulnerability Disclosure
  slug: letsgetchecked-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: LetsGetChecked Trust Center
  slug: letsgetchecked-trust-center
  summary_line: GDPR, HITRUST, NIST, ISO 13485
slug: letsgetchecked
tags:
- Company
- Health
- Healthcare
- Diagnostics
- Laboratory
- Telehealth
- Medical Testing
- Pharmacy
- Order
- Results
- Webhook
- HL7
- LOINC
website: https://www.letsgetchecked.com/
---
