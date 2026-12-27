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
api_count: 1
apis:
- description: Dub is the modern link attribution platform for short links, conversion tracking, and affiliate programs.
  name: Dub API
  slug: dub-api
artifact_total: 2
common:
- group: operate
  title: ''
  type: Support
  url: https://support.dubapp.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://dev.dubapp.com/
- group: design
  href: https://artifacts.apis.io/dubapp-com/conformance/dubapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dubapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dubapp-com/llms/dubapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dubapp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/dubapp-com/hosts/dubapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dubapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dubapp-com/vendors/dubapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dubapp-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.dubapp.com/team/erik-wang
- group: auth
  href: https://artifacts.apis.io/dubapp-com/security/dubapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dubapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dubapp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dubapp.com/blog
created: '2026-10-25'
description: Dub operates a copy‑trading marketplace that lets retail investors select from over 200 creators and automatically replicate their trades in US‑listed securities and ETFs. The service is provided through DASTA Financial, an SEC‑registered broker‑dealer and member of FINRA, with accounts insured up to $500,000 by SIPC. Dub’s platform is built for security and regulatory compliance, offering investors a way to follow verified investment strategies.
image: https://framerusercontent.com/images/dRR65d9UUsLU5m5No4FXIKUUmRE.png
layout: provider
modified: '2026-10-25'
name: Dub
nav: Providers
network: true
overview: 'Dub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Copy Trading, and Investment.


  Dub''s developer surface includes support, documentation, engineering blog, and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 20.6
      score: 7.5
      weight: 0.15
    base: 8.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dubapp-com/dubapp-com-2026-11-03T131242.png
security:
- kind: domain-security
  name: Dub Domain Security
  slug: dubapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dubapp-com
tags:
- Company
- Fintech
- Copy Trading
- Investment
website: https://www.dubapp.com/
---
