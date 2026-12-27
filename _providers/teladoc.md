---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: REST API for the Teladoc Health Solo virtual-care platform. Manages patients, appointments, waiting rooms, appointment slots, visit notes, attachments, patient documents, episodes of care, encounter r
  name: Teladoc Health Solo External API
  slug: teladoc-health-solo-external-api
artifact_total: 8
asyncapis:
- description: ''
  name: Teladoc Webhooks
  slug: teladoc-webhooks
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teladoc-health
- group: other
  title: ''
  type: ForOrganizations
  url: https://www.teladochealth.com/organizations
- group: other
  title: ''
  type: ForIndividuals
  url: https://www.teladochealth.com/individuals
- group: build
  title: ''
  type: ForClinicians
  url: https://www.teladochealth.com/clinicians
- group: other
  title: ''
  type: Solutions
  url: https://www.teladochealth.com/organizations/solutions
- group: company
  title: ''
  type: News
  url: https://www.teladochealth.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.teladochealth.com/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.teladochealth.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.teladochealth.com/security-privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.teladochealth.com/contact
- group: company
  title: ''
  type: Website
  url: https://www.teladochealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-documentation.teladochealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://intouchhealth.github.io/solo-slate/
- group: docs
  title: ''
  type: APIReference
  url: https://intouchhealth.github.io/solo-slate/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IntouchHealth
- group: auth
  href: https://artifacts.apis.io/teladoc/authentication/teladoc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teladoc-authentication.yml
- group: design
  href: https://artifacts.apis.io/teladoc/conventions/teladoc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teladoc-conventions.yml
- group: design
  href: https://artifacts.apis.io/teladoc/errors/teladoc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teladoc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teladoc/asyncapi/teladoc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/teladoc-webhooks.yml
- group: start
  href: https://artifacts.apis.io/teladoc/sandbox/teladoc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/teladoc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/teladoc/lifecycle/teladoc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teladoc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/teladoc/data-model/teladoc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teladoc-data-model.yml
- group: design
  href: https://artifacts.apis.io/teladoc/conformance/teladoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teladoc-conformance.yml
- group: build
  href: https://artifacts.apis.io/teladoc/packages/teladoc-packages.yml
  title: ''
  type: Packages
  url: packages/teladoc-packages.yml
- group: build
  href: https://artifacts.apis.io/teladoc/packages/teladoc-packages.yml
  title: ''
  type: SDKs
  url: packages/teladoc-packages.yml
- group: auth
  href: https://artifacts.apis.io/teladoc/security/teladoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teladoc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/teladoc/llms/teladoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teladoc-llms.txt
- group: auth
  href: https://artifacts.apis.io/teladoc/security/teladoc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teladoc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teladoc/security/teladoc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/teladoc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teladoc/conformance/teladoc-conformance.yml
  title: ''
  type: Compliance
  url: conformance/teladoc-conformance.yml
- group: operate
  href: https://artifacts.apis.io/teladoc/changelog/teladoc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/teladoc-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/teladoc/plans/teladoc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teladoc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teladoc/rate-limits/teladoc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teladoc-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://www.teladochealth.com/helpcenter
- group: company
  title: ''
  type: Blog
  url: https://www.teladochealth.com/library
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teladochealth.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teladochealth.com/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://member.teladoc.com/registration
- group: start
  title: ''
  type: Login
  url: https://member.teladoc.com/signin
- group: commercial
  href: https://artifacts.apis.io/teladoc/terms/teladoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teladoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teladoc/privacy/teladoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teladoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/teladoc/eligibility/teladoc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/teladoc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/teladoc/ai-preferences/teladoc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/teladoc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/teladoc/data-license/teladoc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/teladoc-data-license.yml
created: '2026-07-17'
description: 'Teladoc Health is a global virtual-care company providing telehealth, mental and behavioral health, chronic-condition management, and expert medical opinion services. Its developer surface is the Solo platform: a partner-gated REST API (the Solo External API, served under /qapi/v1 on visitnow.org) for patients, appointments, waiting rooms, visit notes, episodes of care, encounter reports, virtual nursing, and webhooks, plus native iOS and Android Mobile SDKs for embedding virtual care into partner applications. Access is granted under a partner agreement and Business Associate Agreement (BAA); requests authenticate with a static Api-Key header. Sector: healthtech.'
finops:
- has_sources: true
  method: derived
  name: Teladoc Finops
  primary_unit: ''
  service_category: ''
  slug: teladoc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teladoc.png
layout: provider
modified: '2026-08-15'
name: Teladoc
nav: Providers
network: true
overview: 'Teladoc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Telehealth, Virtual Care, and Healthcare.


  The Teladoc catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Teladoc''s developer surface includes product news, documentation, API reference, authentication, sandbox, changelog, support, and 37 more developer resources.'
plans:
- name: Teladoc Plans Pricing
  plan_count: 0
  slug: teladoc-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Teladoc Rate Limits
  slug: teladoc-rate-limits
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 12.1
      score: 26.7
      weight: 0.15
    base: 45.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.67
  coverage:
    artifact_dirs: 30
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 47.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teladoc/teladoc-2026-08-17T082301.png
security:
- kind: authentication
  name: Teladoc Authentication
  slug: teladoc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Teladoc Domain Security
  slug: teladoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Teladoc Vulnerability Disclosure
  slug: teladoc-vulnerability-disclosure
  summary_line: contact published
slug: teladoc
tags:
- Company
- Health Tech
- Telehealth
- Virtual Care
- Healthcare
- Behavioral Health
- Webhook
- Mental Health
website: https://www.teladochealth.com
---
