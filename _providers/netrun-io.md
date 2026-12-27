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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/netrun-io/llms/netrun-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netrun-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/netrun-io/well-known/netrun-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netrun-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/netrun-io/hosts/netrun-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netrun-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/netrun-io/security/netrun-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netrun-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netrun.io/
- group: docs
  title: ''
  type: Documentation
  url: https://netrun.io/b2b/documentation
- group: company
  title: ''
  type: Blog
  url: https://netrun.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netrun.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netrun.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://netrun.io/pricing
coverage:
  checked: '2026-11-19'
  detail: Documentation page https://netrun.io/b2b/documentation provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://netrun.io/b2b/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Netrun provides a free hosting platform for websites, landing pages, online stores, portfolios, games, as well as Telegram, Discord, and VK bots, without requiring users to set up or maintain their own servers. Users upload code or a repository, answer a few setup questions, and Netrun automatically builds, deploys, and monitors the project, offering continuous operation 24/7. The service includes free tiers for both sites and bots, with optional paid plans for additional resources, and supports a wide range of programming languages and frameworks.
image: https://netrun.io/og.png
layout: provider
modified: '2026-11-19'
name: Netrun
nav: Providers
network: true
overview: 'Netrun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, Free Tier, Bots, and Deployment.


  Netrun''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netrun Domain Security
  slug: netrun-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netrun-io
tags:
- Company
- Hosting
- Free Tier
- Bots
- Deployment
website: https://netrun.io/
---
