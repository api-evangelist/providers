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
  href: https://artifacts.apis.io/nivati/hosts/nivati-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nivati-hosts.yml
- group: other
  href: https://artifacts.apis.io/nivati/vendors/nivati-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nivati-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nivati.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.nivati.com/support
- group: start
  title: ''
  type: SignUp
  url: https://www.nivati.com/sign-up-pro-form-1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nivati.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nivati.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.nivati.com/blog
- group: auth
  href: https://artifacts.apis.io/nivati/security/nivati-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nivati-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nivati.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nivati.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Nivati provides a holistic mental health platform designed for companies of any size, offering tools for employee well‑being, stress management, and mental health awareness. The solution includes personalized content, analytics, and integration capabilities to help organizations prioritize mental health and improve overall workplace productivity.
image: https://cdn.prod.website-files.com/62eae87cb2ed395a998943f6/65d69c3af5cfe60721d0ff79_4%20core%20features%20HQ%402x.png
layout: provider
modified: '2026-12-17'
name: Nivati
nav: Providers
network: true
overview: 'Nivati is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mental Health, Employee Wellbeing, therapy services, and AI Companion.


  Nivati''s developer surface includes support, signup flow, engineering blog, and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 12.1
      score: 10.4
      weight: 0.15
    base: 11.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nivati Domain Security
  slug: nivati-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nivati
tags:
- Mental Health
- Employee Wellbeing
- therapy services
- AI Companion
website: https://www.nivati.com
---
