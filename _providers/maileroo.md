---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Maileroo Agentic Access
  operation_count: 5
  slug: maileroo-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://smtp.maileroo.com
  baseurl_source: declared
  description: Send transactional and bulk emails
  name: Maileroo Emails API
  slug: maileroo-emails-api
- baseURL: https://smtp.maileroo.com
  baseurl_source: declared
  description: Manage scheduled email deliveries
  name: Maileroo Scheduled API
  slug: maileroo-scheduled-api
- baseURL: https://api.maileroo.com
  baseurl_source: declared
  description: Maileroo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Maileroo API
  slug: maileroo-api
artifact_total: 13
collections:
- collection_type: open
  name: Maileroo Email API
  slug: open-maileroo-email-api
- collection_type: open
  name: Maileroo Email Emails API
  slug: open-maileroo-emails-api
- collection_type: open
  name: Maileroo Email Emails Scheduled API
  slug: open-maileroo-scheduled-api
common:
- group: commercial
  href: https://artifacts.apis.io/maileroo/plans/maileroo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maileroo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maileroo/rate-limits/maileroo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maileroo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maileroo/finops/maileroo-finops.yml
  title: ''
  type: FinOps
  url: finops/maileroo-finops.yml
- group: company
  title: ''
  type: Website
  url: https://maileroo.com/
- group: agent
  href: https://artifacts.apis.io/maileroo/agentic-access/maileroo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maileroo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/maileroo/security/maileroo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maileroo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/maileroo/authentication/maileroo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maileroo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maileroo
- group: start
  title: ''
  type: DeveloperPortal
  url: https://maileroo.com/for/developers
- group: docs
  title: ''
  type: Documentation
  url: https://maileroo.com/docs/
- group: start
  title: ''
  type: SignUp
  url: https://app.maileroo.com/account/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.maileroo.com/account/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maileroo
- group: commercial
  title: ''
  type: Pricing
  url: https://maileroo.com/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://maileroo.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://maileroo.com/blog
- group: company
  title: ''
  type: BlogFeed
  url: https://maileroo.com/blog/feed
- group: docs
  title: ''
  type: APIReference
  url: https://maileroo.com/docs/api-reference/emails/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://maileroo.com/docs
- group: operate
  title: ''
  type: Support
  url: https://maileroo.com/help
- group: operate
  title: ''
  type: ChangeLog
  url: https://maileroo.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.maileroo.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maileroo.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maileroo.com/legal/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://maileroo.com/trust-center
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://maileroo.com/legal/service-level-agreement
- group: design
  title: ''
  type: Webhooks
  url: https://maileroo.com/features/webhooks
- group: company
  title: ''
  type: About
  url: https://maileroo.com/about
- group: operate
  title: ''
  type: Contact
  url: https://maileroo.com/contact-us
created: '2025-02-06'
description: Maileroo (operated by Maileroo Group Pty Ltd) is an email delivery platform offering an SMTP relay and a REST Email API for sending transactional, bulk, templated and scheduled email, along with inbound email routing, email testing inboxes, OTP verification, webhooks, delivery analytics, suppression management and official libraries and SDKs for popular programming languages.
finops:
- has_sources: false
  method: generated
  name: Maileroo Finops
  primary_unit: request
  service_category: API
  slug: maileroo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maileroo.png
layout: provider
modified: '2026-12-24'
name: Maileroo
nav: Providers
network: true
overview: 'Maileroo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Emails API, Scheduled API, and 1 more. Tagged areas include Email, Email API, Email Delivery, Email Testing, and Inbound Email.


  The Maileroo catalog on APIs.io includes 1 Spectral governance ruleset.


  Maileroo''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, API reference, getting-started guide, and 22 more developer resources.'
plans:
- name: Maileroo Plans Pricing
  plan_count: 3
  slug: maileroo-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Maileroo Rate Limits
  slug: maileroo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Maileroo API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: maileroo-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.83
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.0
  facets:
    access_clarity: 48.9
    contract_governance: 13.6
    contract_quality: 38.7
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 33.3
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maileroo/maileroo-2026-06-20T184856.png
security:
- kind: authentication
  name: Maileroo Authentication
  slug: maileroo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Maileroo Domain Security
  slug: maileroo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maileroo
tags:
- Email
- Email API
- Email Delivery
- Email Testing
- Inbound Email
- Marketing Email
- SMTP
- Transactional Email
website: https://maileroo.com/
---
