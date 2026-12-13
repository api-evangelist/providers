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
    agent_skills: documented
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/speculus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/speculus/plans/speculus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speculus-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/speculus/hosts/speculus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/speculus-hosts.yml
- group: other
  href: https://artifacts.apis.io/speculus/vendors/speculus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/speculus-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://speculus.co/signup
- group: auth
  href: https://artifacts.apis.io/speculus/security/speculus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speculus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speculus.co
- group: docs
  title: ''
  type: Documentation
  url: https://speculus.co/solutions/api
- group: company
  title: ''
  type: Blog
  url: https://speculus.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://speculus.co/pricing
- group: operate
  title: ''
  type: Contact
  url: https://speculus.co/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speculus.co/privacy
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.speculus.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Speculus provides a real‑time IP enrichment API that transforms any IP address into a comprehensive intelligence object. The service returns threat scores, geolocation, ASN details, proxy/VPN/Tor detection, and human‑readable verdicts. Designed for developers, it offers a single REST endpoint with low latency, bulk lookup support, and streaming options, backed by a global network of edge POPs. The platform targets security teams, threat analysts, and any application needing automated network intelligence.
layout: provider
modified: '2026-12-05'
name: Speculus
nav: Providers
network: true
overview: 'Speculus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP Enrichment, Threat Intelligence, Security, and Real-Time.


  Speculus'' developer surface includes signup flow, documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Speculus Plans Pricing
  plan_count: 2
  slug: speculus-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Speculus Domain Security
  slug: speculus-domain-security
  summary_line: TLSv1.3
slug: speculus
tags:
- Company
- IP Enrichment
- Threat Intelligence
- Security
- Real-Time
website: https://speculus.co
---
