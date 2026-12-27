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
- group: auth
  href: https://artifacts.apis.io/tomocredit/security/tomocredit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomocredit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tomocredit.com/
- group: company
  title: ''
  type: Blog
  url: https://tomocredit.com/blog
- group: operate
  title: ''
  type: Support
  url: https://tomocredit.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tomocredit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tomocredit.com/privacypolicy
- group: commercial
  href: https://artifacts.apis.io/tomocredit/terms/tomocredit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tomocredit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tomocredit/privacy/tomocredit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tomocredit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tomocredit/eligibility/tomocredit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tomocredit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tomocredit/ai-preferences/tomocredit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tomocredit-ai-preferences.yml
created: '2026-07-17'
description: TomoCredit is a consumer fintech that helps people build credit without requiring a credit score or prior credit history. Its flagship products are the Tomo Card, a credit-building card marketed as an all-new black card, and TomoBoost, an AI-powered credit-building tool. The company positions itself around fast approval (apply in minutes), no credit-history requirement, and cardmember benefits and coverage it values at over $1,300, aiming to help thin-file consumers such as newcomers and students establish and grow their credit. TomoCredit was surfaced through the Techstars portfolio and added to the API Evangelist network.
image: https://tomocredit.com/images/tomo_card_women.webp
layout: provider
modified: '2026-07-21'
name: TomoCredit
nav: Providers
network: true
overview: 'TomoCredit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Credit, and Credit Cards.


  TomoCredit''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tomocredit/tomocredit-2026-09-02T163859.png
security:
- kind: domain-security
  name: TomoCredit Domain Security
  slug: tomocredit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tomocredit
tags:
- Company
- Financial Services
- Fintech
- Credit
- Credit Cards
- Consumer Finance
- Credit Building
website: https://tomocredit.com/
---
