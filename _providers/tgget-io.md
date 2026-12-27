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
- description: TGGET provides a REST API documented at the API reference page.
  name: TGGET API
  slug: tgget-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tgget-io/plans/tgget-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tgget-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tgget-io/hosts/tgget-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tgget-io-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://tgget.io/register
- group: auth
  title: ''
  type: Security
  url: https://tgget.io/policies/security
- group: auth
  href: https://artifacts.apis.io/tgget-io/security/tgget-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tgget-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tgget.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tgget.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://tgget.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://tgget.io/plans
- group: commercial
  title: ''
  type: Pricing
  url: https://tgget.io/plans
- group: operate
  title: ''
  type: Support
  url: https://tgget.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tgget.io/policies/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tgget.io/policies/terms
coverage:
  checked: '2026-11-26'
  detail: API documentation provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 0
    url: https://api.tgget.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: TGGET provides a niche research platform that helps entrepreneurs validate business ideas by measuring search demand, analyzing competitors, and generating detailed reports. Users can access the service via a web interface or programmatically through a REST API and MCP server, receiving JSON responses with insights on market potential, customer pains, MVP suggestions, and go‑to‑market strategies. The platform offers free and paid plans, integrates with Google Play and the Apple App Store, and supports automation through tools like Claude, Cursor, and custom scripts.
image: https://tgget.io/images/og-en.png
layout: provider
modified: '2026-11-25'
name: TGGET
nav: Providers
network: true
overview: 'TGGET is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Niche Research, Startup Tools, and Market Analysis.


  TGGET''s developer surface includes signup flow, documentation, API reference, getting-started guide, pricing, support, and 7 more developer resources.'
plans:
- name: TGGET Plans Pricing
  plan_count: 3
  slug: tgget-io-plans-pricing
- name: TGGET Plans
  plan_count: 3
  slug: tgget-io-plans
random_paper: 0
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 25.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TGGET Domain Security
  slug: tgget-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tgget-io
tags:
- Company
- Niche Research
- Startup Tools
- Market Analysis
website: https://tgget.io/
---
