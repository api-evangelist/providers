---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/onetext/plans/onetext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onetext-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onetext/changelog/onetext-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onetext-changelog.yml
- group: auth
  href: https://artifacts.apis.io/onetext/authentication/onetext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onetext-authentication.yml
- group: agent
  href: https://artifacts.apis.io/onetext/llms/onetext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onetext-llms.txt
- group: agent
  href: https://artifacts.apis.io/onetext/well-known/onetext-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onetext-well-known.yml
- group: other
  href: https://artifacts.apis.io/onetext/hosts/onetext-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onetext-hosts.yml
- group: other
  href: https://artifacts.apis.io/onetext/vendors/onetext-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onetext-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://home.onetext.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://home.onetext.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://home.onetext.com/pricing
- group: start
  title: ''
  type: Login
  url: https://onetext.com/login
- group: company
  title: ''
  type: Blog
  url: https://home.onetext.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.onetext.com/articles/1859988467-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onetext.com/
- group: auth
  href: https://artifacts.apis.io/onetext/security/onetext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onetext-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://home.onetext.com/
- group: commercial
  href: https://artifacts.apis.io/onetext/terms/onetext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onetext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onetext/privacy/onetext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onetext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onetext/eligibility/onetext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onetext-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/onetext/data-license/onetext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onetext-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://api.onetext.com/api/mcp
  - status: null
    url: https://onetext.com/api/mcp
  - status: 403
    url: https://docs.onetext.com/mcp
  - status: 200
    url: https://home.onetext.com/
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: OneText provides a text‑to‑buy platform that enables ecommerce merchants to send SMS campaigns where shoppers can reply and complete purchases directly in the conversation. The service includes AI smart replies, payment processing via PayPal, Stripe, Maverick or Authorize.net, and integrates with Shopify, WooCommerce and Salesforce Commerce Cloud.
image: https://cdn.prod.website-files.com/65494a7bcadbde828287c9e0/65498dcde4a775933ae41ee3_OG%20Image%20compress.jpg
layout: provider
modified: '2026-10-25'
name: OneText
nav: Providers
network: true
overview: 'OneText is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Text to Buy, E-Commerce, SMS Marketing, Conversational Sales, and AI Smart Replies.


  OneText''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: OneText Plans Pricing
  plan_count: 1
  slug: onetext-plans-pricing
random_paper: 15
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onetext/onetext-2026-11-03T140607.png
security:
- kind: authentication
  name: OneText Authentication
  slug: onetext-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OneText Domain Security
  slug: onetext-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onetext
tags:
- Text to Buy
- E-Commerce
- SMS Marketing
- Conversational Sales
- AI Smart Replies
- Payments
- Cart Recovery
website: https://home.onetext.com/
---
