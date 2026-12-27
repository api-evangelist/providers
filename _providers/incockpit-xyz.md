---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Real-time crypto intelligence dashboard API.
  name: Incockpit API
  slug: incockpit-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/incockpit-xyz/plans/incockpit-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/incockpit-xyz-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/incockpit-xyz/security/incockpit-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/incockpit-xyz-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/incockpit-xyz/llms/incockpit-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incockpit-xyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/incockpit-xyz/well-known/incockpit-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incockpit-xyz-security.txt
- group: auth
  href: https://artifacts.apis.io/incockpit-xyz/well-known/incockpit-xyz-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/incockpit-xyz-app-security.txt
- group: agent
  href: https://artifacts.apis.io/incockpit-xyz/well-known/incockpit-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incockpit-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/incockpit-xyz/hosts/incockpit-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incockpit-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/incockpit-xyz/vendors/incockpit-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incockpit-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://incockpit.xyz/terms
- group: operate
  title: ''
  type: Support
  url: https://incockpit.xyz/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://incockpit.xyz/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://incockpit.xyz/pricing
- group: company
  title: ''
  type: Blog
  url: https://incockpit.xyz/blog
- group: auth
  href: https://artifacts.apis.io/incockpit-xyz/security/incockpit-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/incockpit-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/incockpit-xyz/security/incockpit-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incockpit-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incockpit.xyz/
coverage:
  checked: '2026-11-12'
  detail: No machine-readable API specification found despite API reference page.
  evidence:
  - status: 200
    url: https://app.incockpit.xyz/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Cockpit provides a real-time crypto intelligence dashboard offering live prices, AI analysis, whale flow, news, and social signals in a customizable interface. It aggregates market data, news, and social metrics to help users track DeFi, memecoin trends, and portfolio performance without requiring a credit card.
image: https://incockpit.xyz/api/og/site?v=7
layout: provider
modified: '2026-11-12'
name: Cockpit
nav: Providers
network: true
overview: 'Cockpit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Dashboards, Real-Time, Artificial Intelligence, and DeFi.


  Cockpit''s developer surface includes support, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Cockpit Plans Pricing
  plan_count: 3
  slug: incockpit-xyz-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 20.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 21.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incockpit-xyz/incockpit-xyz-2026-12-08T220336.png
security:
- kind: domain-security
  name: Cockpit Domain Security
  slug: incockpit-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cockpit Vulnerability Disclosure
  slug: incockpit-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: incockpit-xyz
tags:
- Cryptocurrency
- Dashboards
- Real-Time
- Artificial Intelligence
- DeFi
website: https://incockpit.xyz/
---
