---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for CleanBoss platform (no machine-readable spec discovered)
  name: CleanBoss API
  slug: cleanboss-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cleanboss/llms/cleanboss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleanboss-llms.txt
- group: agent
  href: https://artifacts.apis.io/cleanboss/well-known/cleanboss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleanboss-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleanboss/hosts/cleanboss-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleanboss-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleanboss/vendors/cleanboss-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleanboss-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cleanboss.co/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cleanboss.co/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.cleanboss.co/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.cleanboss.co/account/login
- group: auth
  href: https://artifacts.apis.io/cleanboss/security/cleanboss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanboss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cleanboss.co
- group: commercial
  href: https://artifacts.apis.io/cleanboss/terms/cleanboss-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleanboss-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleanboss/privacy/cleanboss-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleanboss-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleanboss/eligibility/cleanboss-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleanboss-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleanboss/ai-preferences/cleanboss-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleanboss-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleanboss/data-license/cleanboss-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleanboss-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: Home page loads JavaScript and provides no machine-readable API spec.
  evidence:
  - status: 200
    url: https://www.cleanboss.co
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-08'
description: CleanBoss is a consumer products brand offering non‑toxic, botanically‑derived cleaning solutions. Founded by Joy Mangano and Armando Christian Pérez, the company sells multi‑surface cleaners, laundry sheets, fruit‑and‑veggie washes, and other eco‑friendly products through its Shopify storefront. The brand emphasizes safety, effectiveness, and a “cleaning revolution” with a 100 % money‑back guarantee and free shipping on orders over $45.
image: https://www.cleanboss.co/cdn/shop/files/favicon-32x32_f475c7c3-8c4f-4a08-b2e2-f6883cab297c_180x180.png?v=1614339365
layout: provider
modified: '2026-10-08'
name: CleanBoss
nav: Providers
network: true
overview: CleanBoss is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Products, Cleaning, Eco-friendly, and E-Commerce.
random_paper: 34
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleanboss/cleanboss-2026-11-03T124338.png
security:
- kind: domain-security
  name: CleanBoss Domain Security
  slug: cleanboss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cleanboss
tags:
- Company
- Consumer Products
- Cleaning
- Eco-friendly
- E-Commerce
website: https://www.cleanboss.co
---
