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
  href: https://artifacts.apis.io/mural-health/security/mural-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mural-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.muralhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.muralhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.muralhealth.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.muralhealth.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.muralhealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.muralhealth.com/terms-of-service
created: '2026-07-17'
description: Mural Health is a clinical research technology company whose Mural Link platform manages the clinical trial participant experience end to end. Founded by the team that created ClinCard, Mural Health provides integrated participant payments across 10+ global methods (Venmo, PayPal, Zelle, Revolut, bank transfer, virtual and physical prepaid debit cards, and check via mail), in-app travel and rideshare coordination (Uber, Lyft), participant messaging and calendar syncing, and real-time satisfaction analytics for research sites and sponsors. The company works with leading pharmaceutical sponsors, CROs, and site networks to reduce trial dropout and administrative burden across studies in 75+ countries, and is backed by Bessemer Venture Partners. Mural Health does not currently publish a public API, developer portal, or SDKs; system integrations are delivered through partnerships (e.g., ClinOne, Clinical Ink).
image: https://cdn.prod.website-files.com/631b608bce6e7581e26ba3bc/68ed3f76917a46fad958c99e_og_mural-health.webp
layout: provider
modified: '2026-07-20'
name: Mural Health
nav: Providers
network: true
overview: 'Mural Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Trials, Clinical Research, and Patient Engagement.


  Mural Health''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mural-health/mural-health-2026-08-07T184439.png
security:
- kind: domain-security
  name: Mural Health Domain Security
  slug: mural-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mural-health
tags:
- Company
- Healthcare
- Clinical Trials
- Clinical Research
- Patient Engagement
- Payments
- Life Sciences
website: https://www.muralhealth.com/
---
