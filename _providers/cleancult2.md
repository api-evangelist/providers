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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cleancult2/hosts/cleancult2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleancult2-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleancult2/vendors/cleancult2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleancult2-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cleancult.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.cleancult.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cleancult.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.cleancult.com/login
- group: auth
  href: https://artifacts.apis.io/cleancult2/security/cleancult2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleancult2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cleancult.com
- group: commercial
  href: https://artifacts.apis.io/cleancult2/terms/cleancult2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleancult2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleancult2/privacy/cleancult2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleancult2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleancult2/eligibility/cleancult2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleancult2-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleancult2/ai-preferences/cleancult2-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleancult2-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleancult2/data-license/cleancult2-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleancult2-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: Cleancult provides cleaning products and has no developer API.
  evidence:
  - status: 200
    url: https://www.cleancult.com
  reason: not-a-software-company
  state: none
created: '2026-10-08'
description: Cleancult is a sustainable cleaning products company offering refillable, eco‑friendly cleaning solutions for home and personal care. Their mission is to reduce single‑use plastic waste by providing reusable aluminum bottles and paper‑based refills for soaps, detergents, and sprays. The brand emphasizes powerful, chemical‑free formulas, a subscription‑style refill ritual, and a commitment to environmental stewardship, aiming to make clean living both effective and environmentally responsible.
image: https://wwww.cleancult.com/api/images/og?slug=/
layout: provider
modified: '2026-10-08'
name: Cleancult2
nav: Providers
network: true
overview: 'Cleancult2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sustainability, Cleaning, Eco-friendly, Refill, and Consumer Goods.


  Cleancult2''s developer surface includes support and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/cleancult2/cleancult2-2026-11-03T124330.png
security:
- kind: domain-security
  name: Cleancult2 Domain Security
  slug: cleancult2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cleancult2
tags:
- Sustainability
- Cleaning
- Eco-friendly
- Refill
- Consumer Goods
website: https://www.cleancult.com
---
