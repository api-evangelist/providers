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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Analytics API providing real‑time site metrics via a script, documented at the provider's docs site.
  name: Lomen Analytics API
  slug: lomen-analytics-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/lomenanalytics-com/plans/lomenanalytics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lomenanalytics-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lomenanalytics-com/llms/lomenanalytics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lomenanalytics-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lomenanalytics-com/well-known/lomenanalytics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lomenanalytics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lomenanalytics-com/hosts/lomenanalytics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lomenanalytics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lomenanalytics-com/vendors/lomenanalytics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lomenanalytics-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lomenanalytics.com/terms
- group: auth
  title: ''
  type: Security
  url: https://lomenanalytics.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lomenanalytics.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lomenanalytics.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://lomenanalytics.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://lomenanalytics.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://lomenanalytics.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://lomenanalytics.com/blog
- group: auth
  href: https://artifacts.apis.io/lomenanalytics-com/security/lomenanalytics-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lomenanalytics-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lomenanalytics-com/security/lomenanalytics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lomenanalytics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lomenanalytics.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://lomenanalytics.com/mcp
  - status: 200
    url: https://lomenanalytics.com/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Lomen Analytics provides cookie‑free website analytics powered by AI, offering real‑time insights without tracking users via cookies or IP storage. Their platform delivers pageview, visitor, source, and device metrics through a simple script, emphasizing privacy‑first data collection. The service includes features like AI‑driven analytics, security controls, and flexible pricing, targeting businesses seeking compliant, lightweight analytics solutions.
layout: provider
modified: '2026-11-17'
name: Lomen Analytics
nav: Providers
network: true
overview: 'Lomen Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Privacy, Artificial Intelligence, Websites, and Cookie-Free.


  Lomen Analytics'' developer surface includes pricing, getting-started guide, documentation, changelog, engineering blog, and 11 more developer resources.'
plans:
- name: Lomen Analytics Plans Pricing
  plan_count: 3
  slug: lomenanalytics-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 25.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.8
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lomenanalytics-com/lomenanalytics-com-2026-12-08T225238.png
security:
- kind: domain-security
  name: Lomen Analytics Domain Security
  slug: lomenanalytics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lomen Analytics Trust Center
  slug: lomenanalytics-com-trust-center
  summary_line: trust center published
slug: lomenanalytics-com
tags:
- Analytics
- Privacy
- Artificial Intelligence
- Websites
- Cookie-Free
website: https://lomenanalytics.com/
---
