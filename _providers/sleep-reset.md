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
  href: https://artifacts.apis.io/sleep-reset/plans/sleep-reset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sleep-reset-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sleep-reset/llms/sleep-reset-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleep-reset-llms.txt
- group: other
  href: https://artifacts.apis.io/sleep-reset/hosts/sleep-reset-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sleep-reset-hosts.yml
- group: other
  href: https://artifacts.apis.io/sleep-reset/vendors/sleep-reset-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sleep-reset-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.thesleepreset.com/playground
- group: auth
  href: https://artifacts.apis.io/sleep-reset/security/sleep-reset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleep-reset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thesleepreset.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://thesleepreset.com/assessment
- group: company
  title: ''
  type: Blog
  url: https://www.thesleepreset.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.thesleepreset.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://thesleepreset.com/sleep-reset-pricing
- group: operate
  title: ''
  type: Support
  url: https://thesleepreset.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thesleepreset.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thesleepreset.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sleep-reset/
created: '2026-12-23'
description: Sleep Reset is a Y Combinator-backed digital sleep health company offering a personalized, science-backed sleep program built on Cognitive Behavioral Therapy for Insomnia (CBT-I), delivered through its iOS and Android app with one-on-one sleep coaching. It also offers virtual clinician visits, home sleep studies, and sleep apnea and insomnia treatment options, and works with employers, brokers, insurers and sleep providers. No public developer API is advertised on its site.
image: https://simplehabit-static.s3.us-west-2.amazonaws.com/sleepResetCoverImage.jpg
layout: provider
modified: '2026-12-23'
name: Sleep Reset
nav: Providers
network: true
overview: 'Sleep Reset is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep, Insomnia, CBT-I, and Digital Health.


  Sleep Reset''s developer surface includes sandbox, getting-started guide, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Sleep Reset Plans Pricing
  plan_count: 5
  slug: sleep-reset-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Sleep Reset Rate Limits
  slug: sleep-reset-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sleep Reset Domain Security
  slug: sleep-reset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sleep-reset
tags:
- Company
- Sleep
- Insomnia
- CBT-I
- Digital Health
- Healthcare
- Mobile App
- Y Combinator
website: https://www.thesleepreset.com/
---
