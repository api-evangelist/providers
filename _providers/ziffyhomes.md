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
  href: https://artifacts.apis.io/ziffyhomes/plans/ziffyhomes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ziffyhomes-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ziffyhomes/hosts/ziffyhomes-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ziffyhomes-hosts.yml
- group: other
  href: https://artifacts.apis.io/ziffyhomes/vendors/ziffyhomes-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ziffyhomes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ziffyhomes/security/ziffyhomes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ziffyhomes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ziffyhomes.com/
- group: company
  title: ''
  type: About
  url: https://www.ziffyhomes.com/about
- group: start
  title: ''
  type: Login
  url: https://www.ziffyhomes.com/auth/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ziffyhomes.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ziffyhomes.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZiffyHomes
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ziffyhomes.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.ziffyhomes.com/privacy
coverage:
  checked: '2026-12-24'
  detail: ZiffyHomes is a beta-stage rental management web app whose site (home, about, privacy, terms) offers no API, docs host or developer program; /llms.txt and /.well-known/security.txt 404, no package is published on npm or PyPI, and its only GitHub repo (ZiffyHomes/issues) was last pushed in 2018.
  evidence:
  - status: 200
    url: https://www.ziffyhomes.com/
  - status: 200
    url: https://www.ziffyhomes.com/about
  - status: 404
    url: https://www.ziffyhomes.com/llms.txt
  - status: 200
    url: https://github.com/ZiffyHomes
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: ZiffyHomes provides an AI‑first software platform that manages the full rental lifecycle for Indian property owners and brokers. The dashboard enables tenant onboarding, rent tracking, agreement generation, and maintenance handling without requiring a marketplace. It is offered free during beta with a two‑minute setup and no credit‑card requirement.
image: https://ziffyhomes.com/assets/social/og-image.png
layout: provider
modified: '2026-12-24'
name: ZiffyHomes
nav: Providers
network: true
overview: ZiffyHomes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Rentals, Property Management, Artificial Intelligence, Real Estate Software, and Brokerage.
plans:
- name: ZiffyHomes Plans Pricing
  plan_count: 1
  slug: ziffyhomes-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: ZiffyHomes Rate Limits
  slug: ziffyhomes-rate-limits
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.6
      score: 20.0
      weight: 0.15
    base: 14.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZiffyHomes Domain Security
  slug: ziffyhomes-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ziffyhomes
tags:
- Rentals
- Property Management
- Artificial Intelligence
- Real Estate Software
- Brokerage
- Homeowners
website: https://www.ziffyhomes.com/
---
