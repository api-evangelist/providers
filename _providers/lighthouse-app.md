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
- group: agent
  href: https://artifacts.apis.io/lighthouse-app/well-known/lighthouse-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lighthouse-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lighthouse-app/hosts/lighthouse-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lighthouse-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lighthouse-app/vendors/lighthouse-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lighthouse-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lighthouse-app/security/lighthouse-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lighthouse-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lighthouse.app/
- group: docs
  title: ''
  type: Documentation
  url: https://lighthouse.app/learn
- group: company
  title: ''
  type: Blog
  url: https://lighthouse.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lighthouse.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lighthouse.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://lighthouse.app/faq
- group: start
  title: ''
  type: SignUp
  url: https://lighthouse.app/account/dashboard
- group: commercial
  href: https://artifacts.apis.io/lighthouse-app/terms/lighthouse-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lighthouse-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lighthouse-app/privacy/lighthouse-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lighthouse-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lighthouse-app/eligibility/lighthouse-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lighthouse-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lighthouse-app/ai-preferences/lighthouse-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lighthouse-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lighthouse-app/data-license/lighthouse-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lighthouse-app-data-license.yml
created: '2026-10-25'
description: Lighthouse is a technology platform that helps renters earn cash back on lease payments and guides them toward homeownership. By partnering with property managers and offering rewards, the service incentivizes renters to use its marketplace for apartment searches, referrals, and financial education. The company aims to build wealth for renters and simplify the leasing process through a user‑friendly app and web portal.
image: https://cdn.prod.website-files.com/653bd347ae65a0e54d14bea2/6544d6fc0362add1a275ac9e_open-graph.webp
layout: provider
modified: '2026-10-25'
name: Lighthouse
nav: Providers
network: true
overview: 'Lighthouse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Fintech, Rentals, and Cashback.


  Lighthouse''s developer surface includes documentation, engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lighthouse-app/lighthouse-app-2026-11-03T134903.png
security:
- kind: domain-security
  name: Lighthouse Domain Security
  slug: lighthouse-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lighthouse-app
tags:
- Company
- Real Estate
- Fintech
- Rentals
- Cashback
website: https://lighthouse.app/
---
