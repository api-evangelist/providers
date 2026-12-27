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
- description: API reference for Intellics AI services as described on the company's website.
  name: Intellics API
  slug: intellics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/intellics-ai/hosts/intellics-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intellics-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/intellics-ai/vendors/intellics-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intellics-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://intellics.ai/news/9
- group: auth
  href: https://artifacts.apis.io/intellics-ai/security/intellics-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellics-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intellics.ai/
- group: company
  title: ''
  type: Blog
  url: https://intellics.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intellics.ai/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://intellics.ai/services
- group: start
  title: ''
  type: GettingStarted
  url: https://intellics.ai/about
coverage:
  checked: '2026-11-12'
  detail: Developer reference pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://intellics.ai/services
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Intellics K.K. is a Japanese AI services and performance security company based in Tokyo. They develop AI services, mission‑critical software, and provide consulting on security, performance, and cost optimization. Their offerings include AI model integration, MCP servers, and the Kabuken platform for Japanese financial data. They emphasize reliable, fast, and secure systems, with 365‑day support and a focus on transparency and control.
image: https://intellics.ai/og/intellics-ai-1200x630.en.png
layout: provider
modified: '2026-11-12'
name: Intellics K.K.
nav: Providers
network: true
overview: 'Intellics K.K. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Performance, Consulting, and Japan.


  Intellics K.K.''s developer surface includes engineering blog, documentation, getting-started guide, and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellics-ai/intellics-ai-2026-12-08T220909.png
security:
- kind: domain-security
  name: Intellics K.K. Domain Security
  slug: intellics-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: intellics-ai
tags:
- Artificial Intelligence
- Security
- Performance
- Consulting
- Japan
website: https://intellics.ai/
---
