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
api_count: 1
apis:
- description: API for Carepoynt platform
  name: Carepoynt API
  slug: carepoynt-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/carepoynt/hosts/carepoynt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carepoynt-hosts.yml
- group: other
  href: https://artifacts.apis.io/carepoynt/vendors/carepoynt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carepoynt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carepoynt.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carepoynt.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.carepoynt.com/carepoynt-blog/tag/News
- group: company
  title: ''
  type: Blog
  url: https://www.carepoynt.com/carepoynt-blog/tag/blog
- group: auth
  href: https://artifacts.apis.io/carepoynt/security/carepoynt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carepoynt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carepoynt.com/
- group: other
  title: ''
  type: Coverage
  url: '#'
- group: commercial
  href: https://artifacts.apis.io/carepoynt/terms/carepoynt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carepoynt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carepoynt/privacy/carepoynt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carepoynt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carepoynt/eligibility/carepoynt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carepoynt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carepoynt/ai-preferences/carepoynt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carepoynt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carepoynt/data-license/carepoynt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carepoynt-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.carepoynt.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Carepoynt is a healthcare and wellness focused rewards platform that incentivizes healthy behaviors by awarding Poynts for activities such as doctor visits, exercise, and healthy purchases. Users can redeem points for spa treatments, charitable donations, or gifts, while businesses, providers, employers, and payers can engage customers and improve health outcomes through the Carepoynt network.
image: http://static1.squarespace.com/static/59a49528e6f2e1db4cc2bc1d/t/59c19180f6576e6dbb2884ca/1505857922048/carepoynt_2C_horizontal_tagline2.png?format=1500w
layout: provider
modified: '2026-10-07'
name: Carepoynt
nav: Providers
network: true
overview: 'Carepoynt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Rewards, Wellness, and Platform.


  Carepoynt''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carepoynt/carepoynt-2026-11-03T123336.png
security:
- kind: domain-security
  name: Carepoynt Domain Security
  slug: carepoynt-domain-security
  summary_line: TLSv1.3 · HSTS
slug: carepoynt
tags:
- Company
- Healthcare
- Rewards
- Wellness
- Platform
website: https://www.carepoynt.com/
---
