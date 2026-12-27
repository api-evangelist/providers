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
- group: other
  href: https://artifacts.apis.io/hyfix/hosts/hyfix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyfix-hosts.yml
- group: build
  href: https://artifacts.apis.io/hyfix/packages/hyfix-packages.yml
  title: ''
  type: SDKs
  url: packages/hyfix-packages.yml
- group: build
  href: https://artifacts.apis.io/hyfix/packages/hyfix-packages.yml
  title: ''
  type: Packages
  url: packages/hyfix-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HYFIX
- group: auth
  href: https://artifacts.apis.io/hyfix/security/hyfix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyfix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyfix.ai
- group: company
  title: ''
  type: About
  url: https://hyfix.ai/about
- group: company
  title: ''
  type: Blog
  url: https://hyfix.ai/news
- group: operate
  title: ''
  type: Support
  url: https://hyfix.ai/contact
created: '2026-12-16'
description: HYFIX (HYFIX Spatial Intelligence, Inc.) is a Santa Clara, California semiconductor company founded in January 2022 that builds Autonomous Systems Chips for physical AI. Its H1 chip platform integrates positioning, communications, compute and edge AI for autonomous drones, robots and other real-world machines, targeting consumer and FPV, commercial and industrial, and public safety drone applications as a U.S. alternative in the drone supply chain. Backed by Multicoin Capital and Craft Ventures. The company does not publish a public developer API.
image: https://hyfix.ai/hyfix_logo_metatag.png
layout: provider
modified: '2026-12-16'
name: HYFIX
nav: Providers
network: true
overview: 'HYFIX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Drones, Robotics, and Physical AI.


  HYFIX''s developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: HYFIX Plans Pricing
  plan_count: 0
  slug: hyfix-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: HYFIX Rate Limits
  slug: hyfix-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 8.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HYFIX Domain Security
  slug: hyfix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hyfix
tags:
- Company
- Semiconductors
- Drones
- Robotics
- Physical AI
- Edge AI
- Positioning
- Autonomous Systems
website: https://hyfix.ai
---
