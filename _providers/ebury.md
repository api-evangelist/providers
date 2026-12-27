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
- group: company
  title: ''
  type: BlogRSS
  url: https://ebury.com/resources/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/ebury/well-known/ebury-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ebury-online-security.txt
- group: auth
  href: https://artifacts.apis.io/ebury/well-known/ebury-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ebury-help-security.txt
- group: agent
  href: https://artifacts.apis.io/ebury/well-known/ebury-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ebury-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ebury/llms/ebury-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ebury-llms.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ebury.com/
- group: operate
  title: ''
  type: Support
  url: https://help.ebury.com/en/
- group: start
  title: ''
  type: Login
  url: https://online.ebury.com/login/
- group: company
  title: ''
  type: Blog
  url: https://ebury.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.ebury.com/
- group: auth
  href: https://artifacts.apis.io/ebury/security/ebury-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebury-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ebury.com/
- group: other
  href: https://artifacts.apis.io/ebury/compliance/ebury-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ebury-compliance.yml
coverage:
  checked: 2026-09-21
  detail: Developer documentation is only available as JavaScript‑rendered pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 0
    url: https://api.ebury.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-21'
description: Ebury is a global fintech providing international business accounts, multi‑currency payments, FX hedging, trade finance, and business APIs to over 25,000 businesses in more than 160 countries, supporting 140+ currencies. It helps companies manage cross‑border payments, mitigate foreign‑exchange risk, and scale globally through its digital platform.
image: https://cdn.prod.website-files.com/6911cdf6e0645000756617a4/698614febcc9cdb7dfeedd6d_Ebury%20Open%20Graph.jpg
layout: provider
modified: '2026-10-06'
name: Ebury
nav: Providers
network: true
overview: 'Ebury is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, and Internationalapis: [].


  Ebury''s developer surface includes support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    base: 14.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ebury/ebury-2026-10-11T104008.png
security:
- kind: domain-security
  name: Ebury Domain Security
  slug: ebury-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ebury
tags:
- Company
- Fintech
- Payments
- 'Internationalapis: []'
website: https://ebury.com/
---
