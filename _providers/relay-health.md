---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/relay-health/plans/relay-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/relay-health-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/relay-health/hosts/relay-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relay-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/relay-health/vendors/relay-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relay-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/relay-health/security/relay-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relay-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinrelay.app
- group: company
  title: ''
  type: About
  url: https://www.joinrelay.app/about
- group: company
  title: ''
  type: Blog
  url: https://www.joinrelay.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinrelay.app/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://web.joinrelay.app/onboarding
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinrelay.app/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinrelay.app/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/relay-health-inc/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/joinrelay/
- group: other
  title: ''
  type: Email
  url: mailto:hello@joinrelay.app
created: '2026-12-09'
description: Relay Health (joinrelay.app) is a Y Combinator-backed digital recovery program that helps people quit pornography. Relay pairs members with a like-minded peer group and a therapist-designed system of daily accountability and lessons, moving from abstinence to healthy boundaries to self-care. It offers programs for men and women plus resources for spouses, therapists and churches, delivered through its web and mobile app. No public developer API, documentation or API reference was found on its site.
image: https://www.joinrelay.app/og/default.jpg
layout: provider
modified: '2026-12-09'
name: Relay Health
nav: Providers
network: true
overview: 'Relay Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Mental Health, Addiction Recovery, and Peer Support.


  Relay Health''s developer surface includes engineering blog, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Relay Health Plans Pricing
  plan_count: 1
  slug: relay-health-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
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
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relay Health Domain Security
  slug: relay-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: relay-health
tags:
- Company
- Digital Health
- Mental Health
- Addiction Recovery
- Peer Support
- Behavioral Health
- Consumer App
website: https://www.joinrelay.app
---
