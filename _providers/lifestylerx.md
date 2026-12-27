---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/lifestylerx/plans/lifestylerx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lifestylerx-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lifestylerx/hosts/lifestylerx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lifestylerx-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifestylerx/vendors/lifestylerx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lifestylerx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lifestylerx/security/lifestylerx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifestylerx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifestylerx.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://lifestylerx.io/get-started
- group: start
  title: ''
  type: Login
  url: https://lifestylerx.io/login
- group: other
  title: ''
  type: Leadership
  url: https://lifestylerx.io/our-team
- group: operate
  title: ''
  type: Contact
  url: https://lifestylerx.io/for-physicians/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lifestylerx
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@lifestylerx
created: '2026-12-23'
description: LifestyleRx (LifestyleRx Systems Inc.) is a Canadian digital health company that runs 12-week lifestyle-medicine programs led by physicians. The programs cover type 2 diabetes and prediabetes, weight loss, GLP-1 companion support, hypertension, PCOS, fatty liver and other metabolic conditions. They are free with a provincial health card in British Columbia, Alberta and Ontario. The company is backed by Y Combinator. It publishes no public developer API.
image: https://lifestylerx.io/images/homepage/og-image.jpg
layout: provider
modified: '2026-12-23'
name: LifestyleRx
nav: Providers
network: true
overview: 'LifestyleRx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, Lifestyle Medicine, and Diabetes.


  LifestyleRx''s developer surface includes getting-started guide, YouTube channel, and 9 more developer resources.'
plans:
- name: LifestyleRx Plans Pricing
  plan_count: 1
  slug: lifestylerx-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: LifestyleRx Rate Limits
  slug: lifestylerx-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LifestyleRx Domain Security
  slug: lifestylerx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lifestylerx
tags:
- Company
- Digital Health
- Healthcare
- Lifestyle Medicine
- Diabetes
- Metabolic Health
- Telehealth
- Y Combinator
website: https://lifestylerx.io/
---
