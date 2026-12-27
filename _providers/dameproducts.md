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
  band: agent-aware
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dameproducts/llms/dameproducts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dameproducts-llms.txt
- group: agent
  href: https://artifacts.apis.io/dameproducts/well-known/dameproducts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dameproducts-well-known.yml
- group: other
  href: https://artifacts.apis.io/dameproducts/hosts/dameproducts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dameproducts-hosts.yml
- group: other
  href: https://artifacts.apis.io/dameproducts/vendors/dameproducts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dameproducts-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dame.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dame.com/pages/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://dame.com/pages/press
- group: start
  title: ''
  type: Login
  url: https://dame.com/account/login
- group: auth
  href: https://artifacts.apis.io/dameproducts/security/dameproducts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dameproducts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dame.com
- group: commercial
  href: https://artifacts.apis.io/dameproducts/terms/dameproducts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dameproducts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dameproducts/privacy/dameproducts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dameproducts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dameproducts/eligibility/dameproducts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dameproducts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dameproducts/ai-preferences/dameproducts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dameproducts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dameproducts/data-license/dameproducts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dameproducts-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Dameproducts provides an e‑commerce storefront but no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://dame.com/api/graphql
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Dame Products is a consumer‑focused sex‑tech company founded in 2014, offering clinically‑studied vibrators and wellness products. The brand emphasizes ergonomic design, inclusive pleasure, and evidence‑based performance, with a public blog, lab research, and a commitment to sustainability. It operates an e‑commerce storefront at dame.com and provides product manuals, FAQs, and a community quiz to help customers find the right experience.
image: http://dame.com/cdn/shop/files/img20220929_15480079_horizontal_10020a00-18ae-4dc0-af09-9ffe64e979d5.jpg?v=1666089920
layout: provider
modified: '2026-10-22'
name: Dameproducts
nav: Providers
network: true
overview: Dameproducts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sex Tech, Consumer Goods, E-Commerce, and Wellness.
random_paper: 11
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/dameproducts/dameproducts-2026-11-03T130123.png
security:
- kind: domain-security
  name: Dameproducts Domain Security
  slug: dameproducts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dameproducts
tags:
- Company
- Sex Tech
- Consumer Goods
- E-Commerce
- Wellness
website: https://dame.com
---
