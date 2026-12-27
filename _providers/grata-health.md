---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/grata-health/plans/grata-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grata-health-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/grata-health/hosts/grata-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grata-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/grata-health/vendors/grata-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grata-health-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.grata-health.com
- group: auth
  href: https://artifacts.apis.io/grata-health/security/grata-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grata-health-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.grata-health.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.grata-health.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.grata-health.com/support
- group: start
  title: ''
  type: SignUp
  url: https://signup.grata-health.com/
- group: start
  title: ''
  type: Login
  url: https://app.grata-health.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grata-health.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grata-health.com/privacy
created: '2026-12-16'
description: Grata Health is a US online mental health and addiction care clinic offering telehealth treatment from licensed doctors and therapists - including medication for opioid use disorder (Suboxone), alcohol use disorder (naltrexone), kratom, gambling and screen-use care, plus therapy for anxiety, depression, insomnia, OCD and PTSD - with support between visits from Sobo, a personal health agent patients can text. It serves patients in Virginia, Ohio, Pennsylvania and Washington, accepts commercial insurance and Medicaid, and runs a partner referral portal for health systems, detox/rehab, PHP/IOP and primary-care teams. Backed by Stellation (vc-portfolio harvest).
image: https://www.grata-health.com/link-preview.jpg
layout: provider
modified: '2026-12-16'
name: Grata Health
nav: Providers
network: true
overview: 'Grata Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Mental Health, and Addiction Treatment.


  Grata Health''s developer surface includes engineering blog, pricing, support, signup flow, and 8 more developer resources.'
plans:
- name: Grata Health Plans Pricing
  plan_count: 3
  slug: grata-health-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Grata Health Rate Limits
  slug: grata-health-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Grata Health Domain Security
  slug: grata-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grata-health
tags:
- Company
- Healthcare
- Telehealth
- Mental Health
- Addiction Treatment
- Substance Use Disorder
- Behavioral Health
website: https://www.grata-health.com
---
