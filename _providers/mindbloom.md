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
  href: https://artifacts.apis.io/mindbloom/security/mindbloom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindbloom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindbloom.com
- group: company
  title: ''
  type: Blog
  url: https://mindbloom.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mindbloom.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mindbloom.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mindbloom.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help-center.mindbloom.com/en/
- group: commercial
  href: https://artifacts.apis.io/mindbloom/terms/mindbloom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mindbloom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mindbloom/privacy/mindbloom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mindbloom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mindbloom/eligibility/mindbloom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mindbloom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mindbloom/data-license/mindbloom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mindbloom-data-license.yml
created: '2026-07-17'
description: Mindbloom is a direct-to-consumer telehealth company offering at-home ketamine-assisted therapy for anxiety, depression, and PTSD, combining psychiatric clinician oversight, guided therapeutic sessions, and peer support. Clients complete a psychiatric evaluation, receive either sublingual tablets or subcutaneous injectable treatments, and are supported through a structured program with monitoring and integration guidance. The company reports having facilitated over 200,000 ketamine therapy sessions. Surfaced as a portfolio company of 8vc and added to the API Evangelist network; enrichment found no public API, developer platform, or developer documentation — Mindbloom is a consumer healthcare service, not an API provider.
image: https://cdn.prod.website-files.com/63a1c97b43b15d4c89e1c2c4/63a2602dfe5e826ce7fb5e0d_open-graph_mindbloom.png
layout: provider
modified: '2026-07-20'
name: Mindbloom
nav: Providers
network: true
overview: 'Mindbloom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Telehealth, Mental Health, and Healthcare.


  Mindbloom''s developer surface includes engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mindbloom/mindbloom-2026-08-07T172926.png
security:
- kind: domain-security
  name: Mindbloom Domain Security
  slug: mindbloom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mindbloom
tags:
- Company
- Health
- Telehealth
- Mental Health
- Healthcare
- Wellness
- Consumer
website: https://mindbloom.com
---
