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
  title: ''
  type: TermsOfService
  url: https://www.goodword.com/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/goodword-com/plans/goodword-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodword-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/goodword-com/well-known/goodword-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodword-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/goodword-com/well-known/goodword-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodword-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodword-com/hosts/goodword-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodword-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodword-com/vendors/goodword-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodword-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodword.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.goodword.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.goodword.com/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://www.goodword.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.goodword.com/
- group: auth
  href: https://artifacts.apis.io/goodword-com/security/goodword-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodword-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodword.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodword.com/pricing
coverage:
  checked: '2026-11-10'
  detail: Provider documentation pages are HTML only with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.goodword.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Goodword is an AI relationship copilot that consolidates everyone you know and puts your network to work the moment it matters. It helps founders and operators manage relationships, leveraging AI to surface insights and automate outreach, turning connections into actionable opportunities across personal and professional networks.
image: https://cdn.prod.website-files.com/69fa6cfcb35d2098a830dd69/6a9095dfa4de26d53d3c7aa0_og-goodword-sitewide.png
layout: provider
modified: '2026-11-10'
name: Goodword
nav: Providers
network: true
overview: 'Goodword is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Relationship Management, Platform, Founders, and Operator.


  Goodword''s developer surface includes engineering blog, documentation, pricing, and 11 more developer resources.'
plans:
- name: Goodword Plans Pricing
  plan_count: 3
  slug: goodword-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodword-com/goodword-com-2026-12-08T212920.png
security:
- kind: domain-security
  name: Goodword Domain Security
  slug: goodword-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: goodword-com
tags:
- Artificial Intelligence
- Relationship Management
- Platform
- Founders
- Operator
website: https://www.goodword.com/
---
