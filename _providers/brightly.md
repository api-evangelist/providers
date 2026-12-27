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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/brightly/plans/brightly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brightly-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/brightly/llms/brightly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightly-llms.txt
- group: other
  href: https://artifacts.apis.io/brightly/hosts/brightly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brightly-hosts.yml
- group: other
  href: https://artifacts.apis.io/brightly/vendors/brightly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brightly-vendors.yml
- group: build
  href: https://artifacts.apis.io/brightly/packages/brightly-packages.yml
  title: ''
  type: SDKs
  url: packages/brightly-packages.yml
- group: build
  href: https://artifacts.apis.io/brightly/packages/brightly-packages.yml
  title: ''
  type: Packages
  url: packages/brightly-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brighterly.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://brighterly.com/help-center/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brighterly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brighterly.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://brighterly.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.brighterly.com/tutor/login
- group: company
  title: ''
  type: Blog
  url: https://brighterly.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brighterly
- group: auth
  href: https://artifacts.apis.io/brightly/security/brightly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brighterly.com/
- group: commercial
  href: https://artifacts.apis.io/brightly/terms/brightly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightly/privacy/brightly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightly/eligibility/brightly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brightly/ai-preferences/brightly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brightly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brightly/data-license/brightly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightly-data-license.yml
coverage:
  checked: 2026-10-06 'Brightly (Brighterly) is an online K‑12 education platform offering personalized math and reading tutoring. It provides 1‑on‑1 lessons, smart practice tools, and a wide range of resources to help students build strong foundations and confidence across grade levels.'
  detail: OpenAPI endpoint https://cs.brighterly.com/openapi.json returns a JavaScript-rendered HTML shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://cs.brighterly.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Brightly (Brighterly) is an online K‑12 education platform offering personalized math and reading tutoring. It provides 1‑on‑1 lessons, smart practice tools, and a wide range of resources to help students build strong foundations.
image: https://brighterly.com/wp-content/uploads/2026/03/Pic_Mobile-17.7-1.png
layout: provider
modified: '2026-10-06'
name: Brightly
nav: Providers
network: true
overview: 'Brightly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-12, Tutoring, Math, and Reading.


  Brightly''s developer surface includes support, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Brightly Plans Pricing
  plan_count: 4
  slug: brightly-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 26.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 25.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightly/brightly-2026-11-03T122624.png
security:
- kind: domain-security
  name: Brightly Domain Security
  slug: brightly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightly
tags:
- Education
- K-12
- Tutoring
- Math
- Reading
- Online
website: https://brighterly.com/
---
