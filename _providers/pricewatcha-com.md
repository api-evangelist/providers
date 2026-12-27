---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for structured product price intelligence.
  name: Pricewatcha API
  slug: pricewatcha-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/pricewatcha-com/conformance/pricewatcha-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pricewatcha-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pricewatcha-com/llms/pricewatcha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricewatcha-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pricewatcha-com/hosts/pricewatcha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pricewatcha-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pricewatcha-com/vendors/pricewatcha-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pricewatcha-com-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://github.com/pricewatcha/pricewatcha-api/tree/main/sdks
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/pricewatcha/pricewatcha-api/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://pricewatcha.com/en/pricewatcha-in-claude-and-chatgpt
- group: auth
  href: https://artifacts.apis.io/pricewatcha-com/authentication/pricewatcha-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pricewatcha-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pricewatcha-com/security/pricewatcha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricewatcha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pricewatcha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pricewatcha.com/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://pricewatcha.com/api/v1/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pricewatcha.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pricewatcha.com/en/terms-of-use
created: '2026-11-21'
description: Pricewatcha is a price‑tracking platform that helps consumers and developers monitor product prices across many online stores. Users can create free accounts, set up price alerts, and integrate structured pricing data into their own applications or AI agents via the Pricewatcha API. The service offers AI‑enhanced insights, a unified dashboard, and supports multiple languages. Based in Germany, Pricewatcha combines AI and price intelligence to ensure shoppers never miss a deal.
image: https://pricewatcha.com/static/img/og-mark-square.png?v=12
layout: provider
modified: '2026-11-21'
name: Pricewatcha
nav: Providers
network: true
overview: 'Pricewatcha is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Price Tracking, Artificial Intelligence, E-Commerce, Consumer, and Developers.


  Pricewatcha''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 24.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.41
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pricewatcha Authentication
  slug: pricewatcha-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pricewatcha Domain Security
  slug: pricewatcha-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pricewatcha-com
tags:
- Price Tracking
- Artificial Intelligence
- E-Commerce
- Consumer
- Developers
website: https://pricewatcha.com/
---
