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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/waza/hosts/waza-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waza-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://waza.co/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wazahq
- group: other
  title: ''
  type: X
  url: https://x.com/waza_hq
- group: auth
  href: https://artifacts.apis.io/waza/security/waza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waza-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: 'Every Waza-owned surface is gone: waza.co and its docs/api subdomains get REFUSED from the domain''s own AWS nameservers, the ReadMe docs project behind docs.waza.co now redirects to an inactive page, and app.lync.global does not resolve, so the payments APIs the site advertised until mid-2026 can no longer be reached.'
  evidence:
  - status: 0
    url: https://waza.co/
  - status: 0
    url: https://docs.waza.co/
  - status: 0
    url: https://api.waza.co/
  - status: 401
    url: https://waza.readme.io/
  - status: 0
    url: https://app.lync.global/create-account
  reason: defunct
  state: none
created: '2026-12-24'
description: Waza (Y Combinator W23, Lagos) is a B2B payments and treasury platform for emerging-market businesses, letting companies without easy dollar access pay suppliers globally in USD, EUR and GBP, and in 2025 launching Lync, a multi-currency business account. Its site once advertised cross-border payment and local payout APIs documented at docs.waza.co; as of 2026-12-24 every Waza-owned host (waza.co, docs.waza.co, api.waza.co, app.lync.global) no longer resolves in DNS and the hosted docs project reports inactive.
layout: provider
modified: '2026-12-24'
name: Waza
nav: Providers
network: true
overview: Waza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, B2B Payments, Cross-Border Payments, and Fintech.
random_paper: 35
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.54
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Waza Domain Security
  slug: waza-domain-security
  summary_line: DNSSEC
slug: waza
tags:
- Company
- Payments
- B2B Payments
- Cross-Border Payments
- Fintech
- Emerging Markets
- Treasury
- Africa
website: https://waza.co/
---
