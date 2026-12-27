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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kartra's inbound developer API. One endpoint, POST only, form-encoded, with the operation selected by `actions[].cmd`. Twenty-nine documented commands cover leads, tags, lists, automation sequences, c
  name: Kartra API
  slug: kartra-api
artifact_total: 13
asyncapis:
- description: ''
  name: Kartra Webhooks
  slug: kartra-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://kartra.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.kartra.com/en/collections/19655232-developers
- group: docs
  title: ''
  type: Documentation
  url: https://support.kartra.com/en/collections/19655232-developers
- group: docs
  title: ''
  type: APIReference
  url: https://support.kartra.com/en/articles/15369013-connecting-to-the-api
- group: start
  title: ''
  type: GettingStarted
  url: https://support.kartra.com/en/articles/15369011-activating-your-app
- group: operate
  title: ''
  type: Support
  url: https://support.kartra.com/en/
- group: company
  title: ''
  type: Blog
  url: https://kartra.com/learning-center/
- group: commercial
  title: ''
  type: Pricing
  url: https://kartra.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://kartra.com/kartra-trial/
- group: start
  title: ''
  type: Login
  url: https://app.kartra.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kartra.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kartra.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://kartra.com/gdpr/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kartra.com/
- group: build
  title: ''
  type: Integrations
  url: https://kartra.com/integrations-and-apis/
- group: auth
  href: https://artifacts.apis.io/kartra/authentication/kartra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kartra-authentication.yml
- group: design
  href: https://artifacts.apis.io/kartra/conventions/kartra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kartra-conventions.yml
- group: design
  href: https://artifacts.apis.io/kartra/errors/kartra-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kartra-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/kartra/rate-limits/kartra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kartra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kartra/plans/kartra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kartra-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/kartra/sandbox/kartra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/kartra-sandbox.yml
- group: design
  href: https://artifacts.apis.io/kartra/lifecycle/kartra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kartra-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kartra/changelog/kartra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kartra-changelog.yml
- group: design
  href: https://artifacts.apis.io/kartra/asyncapi/kartra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kartra-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kartra/data-model/kartra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kartra-data-model.yml
- group: build
  href: https://artifacts.apis.io/kartra/packages/kartra-packages.yml
  title: ''
  type: Packages
  url: packages/kartra-packages.yml
- group: design
  href: https://artifacts.apis.io/kartra/conformance/kartra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kartra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kartra/mcp/kartra-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kartra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kartra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kartra/llms/kartra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kartra-llms.txt
- group: auth
  href: https://artifacts.apis.io/kartra/security/kartra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kartra-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kartra/terms/kartra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kartra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kartra/privacy/kartra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kartra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kartra/compliance/kartra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kartra-compliance.yml
- group: other
  href: https://artifacts.apis.io/kartra/eligibility/kartra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kartra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kartra/ai-preferences/kartra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kartra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kartra/data-license/kartra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kartra-data-license.yml
created: '2026-08-12'
description: 'Kartra is an all-in-one online business platform operated by Kartra, Inc. of Las Vegas, Nevada, that bundles landing pages and funnels, email marketing with automation sequences, checkouts and recurring billing, membership sites and courses, video hosting, calendars and booking, helpdesks, affiliate management and lead scoring into a single subscription. Its developer surface is three distinct things: an inbound API that is a single form-encoded POST endpoint at https://app.kartra.com/api driven by 29 documented `cmd` values and scoped to exactly one lead per call; an outbound API that POSTs 24 JSON lead and commerce events to URLs configured in the account; and an IPN system that POSTs six payment-lifecycle notifications as flat form variables. Kartra publishes no OpenAPI, no SDK in any language, no signed webhooks and no idempotency contract, and it returns HTTP 200 for every outcome including authentication failure — the numeric `type` field in the response body is the real
  error signal.'
finops:
- has_sources: true
  method: derived
  name: Kartra Finops
  primary_unit: account
  service_category: ''
  slug: kartra-finops
  template: false
image: https://kartra.com/wp-content/uploads/2024/06/Kartra-logo-icon-blue-transparent.png
layout: provider
modified: '2026-08-12'
name: Kartra
nav: Providers
network: true
overview: 'Kartra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Automation, Email Marketing, CRM, and Contacts.


  The Kartra catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Kartra''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Kartra Plans Pricing
  plan_count: 8
  slug: kartra-plans-pricing
- name: Kartra Price Estimates
  plan_count: 0
  slug: kartra-price-estimates
random_paper: 5
rate_limits:
- limit_count: 1
  name: Kartra Rate Limits
  slug: kartra-rate-limits
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.6
      facet: regulatory
      mean: 19.5
      score: 30.2
      weight: 0.15
    base: 58.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.13
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 64.3
  previous_composite: 60.1
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kartra/kartra-2026-08-17T081006.png
security:
- kind: authentication
  name: Kartra Authentication
  slug: kartra-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Kartra Domain Security
  slug: kartra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kartra Vulnerability Disclosure
  slug: kartra-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: Consume Kartra events safely
  slug: kartra-consume-events
  url: https://artifacts.apis.io/kartra/skills/kartra-consume-events.md
- name: Create a Kartra lead and tag it
  slug: kartra-create-lead-and-tag
  url: https://artifacts.apis.io/kartra/skills/kartra-create-lead-and-tag.md
- name: Read and update a Kartra contact
  slug: kartra-read-and-update-contact
  url: https://artifacts.apis.io/kartra/skills/kartra-read-and-update-contact.md
- name: Refund a Kartra transaction and reconcile
  slug: kartra-refund-and-reconcile
  url: https://artifacts.apis.io/kartra/skills/kartra-refund-and-reconcile.md
slug: kartra
tags:
- Company
- Marketing Automation
- Email Marketing
- CRM
- Contacts
- E-Commerce
- Payments
- Subscription
- Membership
- Landing Pages
- Webhook
- Software-as-a-Service
website: https://kartra.com/
---
