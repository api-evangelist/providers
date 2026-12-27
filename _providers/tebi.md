---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not published; Tebi provides a POS platform but no developer API is publicly documented.
  name: Tebi API
  slug: tebi-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tebi/plans/tebi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tebi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tebi/changelog/tebi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tebi-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tebi/llms/tebi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tebi-llms.txt
- group: other
  href: https://artifacts.apis.io/tebi/hosts/tebi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tebi-hosts.yml
- group: other
  href: https://artifacts.apis.io/tebi/vendors/tebi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tebi-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.tebi.com/en/articles/712426-how-to-setup-inventory
- group: company
  title: ''
  type: Website
  url: https://tebi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://tebi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tebi.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.tebi.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@tebi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tebi.com/privacy/tebi-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tebi.com/privacy/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://live.tebi.co/backoffice/sign-up
- group: start
  title: ''
  type: Login
  url: https://live.tebi.co/backoffice/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tebi.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.tebi.com/en/articles/496776-changelog
- group: auth
  href: https://artifacts.apis.io/tebi/security/tebi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tebi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tebi/terms/tebi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tebi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tebi/privacy/tebi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tebi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tebi/eligibility/tebi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tebi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tebi/ai-preferences/tebi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tebi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tebi/data-license/tebi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tebi-data-license.yml
coverage:
  checked: '2026-12-13'
  detail: Help center pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://help.tebi.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Tebi is a hospitality management platform that unifies point-of-sale, payments, and back-office operations for restaurants, bars, cafes, bakeries, quick-service venues, and events. The system connects front-of-house service to back-office administration in a single product spanning Point of Sale, Kitchen Display System, Reservations, integrated card Payments (with invoicing and split-bill), QR ordering, inventory management, CRM, recipe management, and AI-driven insights. Tebi is priced on a revenue-based subscription (the first EUR 10k of monthly revenue is free, each additional EUR 10k costs EUR 20/month) with no long-term contracts, and it bundles its own payment processing with transparent per-transaction fees. The company is backed by Index Ventures. Tebi does not currently publish a public developer API, OpenAPI specification, SDKs, or a developer portal; this profile captures its production identity, help center, changelog, status page, and security posture as surfaced
  by the API Evangelist enrichment pipeline.
image: https://framerusercontent.com/images/8ar2g4vkI2wFtLWuZ8LncXUIwM.png
layout: provider
modified: '2026-07-21'
name: Tebi
nav: Providers
network: true
overview: 'Tebi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Point-of-Sale, and Hospitality.


  Tebi''s developer surface includes changelog, getting-started guide, pricing, engineering blog, support, signup flow, and 17 more developer resources.'
plans:
- name: Tebi Plans Pricing
  plan_count: 1
  slug: tebi-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 26.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 25.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tebi/tebi-2026-09-02T162707.png
security:
- kind: domain-security
  name: Tebi Domain Security
  slug: tebi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tebi
tags:
- Company
- Fintech
- Payments
- Point-of-Sale
- Hospitality
- Restaurant
- Reservations
- Inventory
- CRM
website: https://tebi.com
---
