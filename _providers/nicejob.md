---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guides | Where businesses in growth-mode come to learn from experts, explore small business strategies, and gain insight from fellow entrepreneurs.
  name: NiceJob API
  slug: nicejob-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/nicejob/llms/nicejob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nicejob-llms.txt
- group: auth
  href: https://artifacts.apis.io/nicejob/well-known/nicejob-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nicejob-help-security.txt
- group: agent
  href: https://artifacts.apis.io/nicejob/well-known/nicejob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nicejob-well-known.yml
- group: other
  href: https://artifacts.apis.io/nicejob/hosts/nicejob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nicejob-hosts.yml
- group: other
  href: https://artifacts.apis.io/nicejob/vendors/nicejob-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nicejob-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.nicejob.com/en/
- group: company
  title: ''
  type: Newsroom
  url: https://get.nicejob.com/resources/tag/news
- group: auth
  href: https://artifacts.apis.io/nicejob/security/nicejob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nicejob-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nicejob.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nicejob.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://nicejob.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nicejob.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nicejob.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nicejob.com/privacy
coverage:
  checked: '2026-10-28'
  detail: No machine‑readable API spec is published; only human‑readable guides are available.
  evidence:
  - status: 200
    url: https://get.nicejob.com/resources/tag/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: NiceJob provides an AI‑powered reputation marketing platform for service‑based businesses. Its software helps businesses collect and manage customer reviews, automate responses, and improve online visibility across search engines and AI assistants. The platform includes tools for review solicitation, widgets for website display, analytics, and integrations with common business software.
image: https://get.nicejob.com/hubfs/og-home.png
layout: provider
modified: '2026-10-28'
name: NiceJob
nav: Providers
network: true
overview: 'NiceJob is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Reputation Marketing, Artificial Intelligence, Software-as-a-Service, Service Business, and Customer Reviews.


  NiceJob''s developer surface includes support, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: NiceJob Plans Pricing
  plan_count: 0
  slug: nicejob-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: NiceJob Rate Limits
  slug: nicejob-rate-limits
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nicejob/nicejob-2026-11-03T140220.png
security:
- kind: authentication
  name: NiceJob Authentication
  slug: nicejob-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: NiceJob Domain Security
  slug: nicejob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nicejob
tags:
- Reputation Marketing
- Artificial Intelligence
- Software-as-a-Service
- Service Business
- Customer Reviews
website: https://nicejob.com/
---
