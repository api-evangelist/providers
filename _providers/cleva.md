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
- description: Cleva provides a financial services API for deposits, transfers, and card management.
  name: Cleva API
  slug: cleva-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cleva/llms/cleva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleva-llms.txt
- group: auth
  href: https://artifacts.apis.io/cleva/well-known/cleva-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cleva-help-security.txt
- group: agent
  href: https://artifacts.apis.io/cleva/well-known/cleva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleva-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleva/hosts/cleva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleva-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleva/vendors/cleva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleva-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getcleva.com/legal/global/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.getcleva.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getcleva.com/legal/global/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getcleva.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://help.getcleva.com/
- group: auth
  href: https://artifacts.apis.io/cleva/security/cleva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcleva.com
coverage:
  checked: '2026-12-14'
  detail: Help center pages are rendered via JavaScript and provide no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://help.getcleva.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: 'Cleva is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-14'
name: Cleva
nav: Providers
network: true
overview: 'Cleva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Money Transfer, Multi Currency Account, Virtual Card, Savings, and Bill Payments.


  Cleva''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 19.5
      score: 14.4
      weight: 0.15
    base: 15.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cleva Domain Security
  slug: cleva-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cleva
tags:
- Money Transfer
- Multi Currency Account
- Virtual Card
- Savings
- Bill Payments
website: https://www.getcleva.com
---
