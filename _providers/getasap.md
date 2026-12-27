---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/getasap/llms/getasap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getasap-llms.txt
- group: other
  href: https://artifacts.apis.io/getasap/hosts/getasap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getasap-hosts.yml
- group: other
  href: https://artifacts.apis.io/getasap/vendors/getasap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getasap-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getasap/security/getasap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getasap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getasap.us
- group: start
  title: ''
  type: Login
  url: https://getasap.us/portal
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.getasap.us/llms.txt
- group: other
  title: ''
  type: Sitemap
  url: https://www.getasap.us/sitemap.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/get-asap/
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/getasap
- group: other
  title: ''
  type: MediaKit
  url: https://www.getasap.us/company/media-kit
created: '2026-12-16'
description: 'GETASAP (legal entity Blaze Market Inc., San Jose, California; Y Combinator-backed) runs AI-native fresh produce and freight logistics for restaurants and retailers: same-day fresh produce delivery, a cold-chain distribution network serving growers, distributors, restaurants and retailers, freight brokerage, fleet scheduling and voice dispatch, plus demand intelligence and a payments offering. The company publishes a customer portal and an llms.txt site index but no public developer API, documentation or API reference was found on its site.'
image: https://www.getasap.us/og-image.png
layout: provider
modified: '2026-12-16'
name: GETASAP
nav: Providers
network: true
overview: GETASAP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Fresh Produce, and Food Distribution.
plans:
- name: GETASAP Plans Pricing
  plan_count: 0
  slug: getasap-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: GETASAP Rate Limits
  slug: getasap-rate-limits
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GETASAP Domain Security
  slug: getasap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getasap
tags:
- Company
- Logistics
- Freight
- Fresh Produce
- Food Distribution
- Supply Chain
- Artificial Intelligence
website: https://www.getasap.us
---
