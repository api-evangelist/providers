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
- group: agent
  href: https://artifacts.apis.io/greaseboss/llms/greaseboss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greaseboss-llms.txt
- group: other
  href: https://artifacts.apis.io/greaseboss/hosts/greaseboss-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greaseboss-hosts.yml
- group: other
  href: https://artifacts.apis.io/greaseboss/vendors/greaseboss-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greaseboss-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/greaseboss
- group: auth
  href: https://artifacts.apis.io/greaseboss/security/greaseboss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greaseboss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greaseboss.io/
- group: company
  title: ''
  type: Blog
  url: https://greaseboss.io/articles/
- group: operate
  title: ''
  type: Support
  url: https://greaseboss.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greaseboss.io/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://dashboard.greasecloud.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greaseboss
created: '2026-12-16'
description: GreaseBoss is an Australian industrial IoT company (Y Combinator 2020 alumni, founded on the Sunshine Coast, Queensland) that builds grease verification and digital lubrication management technology. Its sensors and GreaseCloud dashboard verify that critical points on mobile equipment and fixed plant receive the right grease, in the right amount, at the right time, serving Tier 1 mining, metals and manufacturing operations. No public developer API is advertised on its website.
image: https://greaseboss.io/wp-content/uploads/2025/04/GBOSS-Logo-Reversed.svg
layout: provider
modified: '2026-12-16'
name: GreaseBoss
nav: Providers
network: true
overview: 'GreaseBoss is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial IoT, Lubrication Management, Predictive Maintenance, and Mining.


  GreaseBoss'' developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: GreaseBoss Plans Pricing
  plan_count: 0
  slug: greaseboss-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: GreaseBoss Rate Limits
  slug: greaseboss-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GreaseBoss Domain Security
  slug: greaseboss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: greaseboss
tags:
- Company
- Industrial IoT
- Lubrication Management
- Predictive Maintenance
- Mining
- Manufacturing
- Asset Management
website: https://greaseboss.io/
---
