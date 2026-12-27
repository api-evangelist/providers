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
  href: https://artifacts.apis.io/levro/hosts/levro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/levro-hosts.yml
- group: other
  href: https://artifacts.apis.io/levro/vendors/levro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/levro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/levro/security/levro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.levro.com
- group: start
  title: ''
  type: Login
  url: https://app.levro.com/
created: '2026-12-23'
description: Levro is a Y Combinator-backed (Summer 2021) San Francisco fintech offering a multicurrency business account and global payments platform. It helps US and international companies hold, convert and pay out in many currencies, with low-cost FX, currency risk management, recipient onboarding, automated multicurrency reconciliation and wire tracking. No public developer API or documentation is published.
image: https://cdn.prod.website-files.com/644a834f2040ea6c30573a10/64514984cbf616a1b40d58b9_icon.png
layout: provider
modified: '2026-12-23'
name: Levro
nav: Providers
network: true
overview: Levro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Banking, and Cross-Border Payments.
plans:
- name: Levro Plans Pricing
  plan_count: 0
  slug: levro-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Levro Rate Limits
  slug: levro-rate-limits
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Levro Domain Security
  slug: levro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: levro
tags:
- Company
- Fintech
- Payments
- Banking
- Cross-Border Payments
- Foreign Exchange
- Multi-Currency
website: https://www.levro.com
---
