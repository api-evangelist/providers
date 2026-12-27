---
access_model:
  confidence: high
  label: Paid with approval-gated API
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://webinarjam.com/pricing/
  - https://support.webinarjam.com/en/articles/15370143-apply-for-an-api-key-for-webinarjam-or-everwebinar
  trial: true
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
api_count: 2
apis:
- description: 'REST API for managing WebinarJam live webinars — list all webinars, retrieve one webinar''s schedules, presenters and custom registration fields, register attendees and return their unique room links, '
  name: WebinarJam API
  slug: api
- description: REST API for managing EverWebinar automated and evergreen webinars — list webinars, read one webinar's detail, register attendees against a specific session date and timezone, list registrants and att
  name: EverWebinar API
  slug: everwebinar-api
artifact_total: 11
asyncapis:
- description: ''
  name: Webinarjam Webhooks
  slug: webinarjam-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://webinarjam.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.webinarjam.com/en/collections/19655423-developer-api
- group: docs
  title: ''
  type: Documentation
  url: https://support.webinarjam.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://support.webinarjam.com/en/articles/15370142-use-webinarjam-and-everwebinar-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://support.webinarjam.com/en/articles/15370144-connect-to-webinarjam-or-everwebinar-api
- group: operate
  title: ''
  type: Support
  url: https://support.webinarjam.com/en/
- group: company
  title: ''
  type: Blog
  url: https://webinarjam.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://webinarjam.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://webinarjam.com/14-day-trial-checkout/
- group: start
  title: ''
  type: Login
  url: https://app.webinarjam.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webinarjam.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webinarjam.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://support.webinarjam.com/en/articles/15370067-understand-account-security-and-technology
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webinarjam.com/
- group: auth
  title: ''
  type: API Key Application
  url: https://support.webinarjam.com/en/articles/15370143-apply-for-an-api-key-for-webinarjam-or-everwebinar
- group: agent
  href: https://artifacts.apis.io/webinarjam/llms/webinarjam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webinarjam-llms.txt
- group: auth
  href: https://artifacts.apis.io/webinarjam/authentication/webinarjam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webinarjam-authentication.yml
- group: operate
  href: https://artifacts.apis.io/webinarjam/rate-limits/webinarjam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webinarjam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/webinarjam/plans/webinarjam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webinarjam-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webinarjam/conventions/webinarjam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webinarjam-conventions.yml
- group: design
  href: https://artifacts.apis.io/webinarjam/errors/webinarjam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webinarjam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webinarjam/lifecycle/webinarjam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webinarjam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webinarjam/asyncapi/webinarjam-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webinarjam-webhooks.yml
- group: build
  href: https://artifacts.apis.io/webinarjam/packages/webinarjam-packages.yml
  title: ''
  type: Packages
  url: packages/webinarjam-packages.yml
- group: design
  href: https://artifacts.apis.io/webinarjam/conformance/webinarjam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webinarjam-conformance.yml
- group: design
  href: https://artifacts.apis.io/webinarjam/data-model/webinarjam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webinarjam-data-model.yml
- group: agent
  href: https://artifacts.apis.io/webinarjam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/webinarjam/security/webinarjam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webinarjam-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/webinarjam/terms/webinarjam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webinarjam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webinarjam/privacy/webinarjam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webinarjam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webinarjam/compliance/webinarjam-compliance.yml
  title: ''
  type: Attestations
  url: compliance/webinarjam-compliance.yml
- group: other
  href: https://artifacts.apis.io/webinarjam/eligibility/webinarjam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webinarjam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/webinarjam/ai-preferences/webinarjam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/webinarjam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/webinarjam/data-license/webinarjam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webinarjam-data-license.yml
created: '2026-05-11'
description: WebinarJam is a live webinar platform for marketing, training, and sales events, while its sibling product EverWebinar provides automated and evergreen webinar replays. Both are published by Genesis Digital LLC and share one REST API that lets integrators list webinars, read webinar detail including schedules, presenters and custom registration fields, register attendees, pull registrant and attendee analytics, and unsubscribe leads. Every operation is a POST carrying a single account-wide 64-character api_key form field over TLS, with separate /webinarjam and /everwebinar base paths on api.webinarjam.com. API access requires a paid subscription plus an application approved by WebinarJam. No OpenAPI, AsyncAPI, MCP server or SDK is published; the reference is a human help centre and outbound custom webhooks are the only event surface.
finops:
- has_sources: true
  method: derived
  name: WebinarJam Finops
  primary_unit: account
  service_category: ''
  slug: webinarjam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/webinarjam.png
layout: provider
modified: '2026-08-13'
name: WebinarJam
nav: Providers
network: true
overview: 'WebinarJam is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Webinars, Marketing, Live Events, Automated Webinars, and Evergreen Webinars.


  The WebinarJam catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  WebinarJam''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: WebinarJam Plans Pricing
  plan_count: 9
  slug: webinarjam-plans-pricing
- name: WebinarJam Price Estimates
  plan_count: 0
  slug: webinarjam-price-estimates
random_paper: 16
rate_limits:
- limit_count: 1
  name: WebinarJam Rate Limits
  slug: webinarjam-rate-limits
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 54.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.15
  coverage:
    artifact_dirs: 30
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
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 56.2
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webinarjam/webinarjam-2026-06-20T201333.png
security:
- kind: authentication
  name: WebinarJam Authentication
  slug: webinarjam-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WebinarJam Domain Security
  slug: webinarjam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: webinarjam-export-and-unsubscribe
  slug: webinarjam-export-and-unsubscribe
  url: https://artifacts.apis.io/webinarjam/skills/webinarjam-export-and-unsubscribe.md
- name: webinarjam-register-attendee
  slug: webinarjam-register-attendee
  url: https://artifacts.apis.io/webinarjam/skills/webinarjam-register-attendee.md
slug: webinarjam
tags:
- Webinars
- Marketing
- Live Events
- Automated Webinars
- Evergreen Webinars
- Lead Generation
- Registration
- Video Streaming
- Marketing Automation
- Software-as-a-Service
website: https://webinarjam.com
---
