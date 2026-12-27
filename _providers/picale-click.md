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
- description: API for Picale Click platform
  name: Picale Click API
  slug: picale-click-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/picale-click/hosts/picale-click-hosts.yml
  title: ''
  type: Hosts
  url: hosts/picale-click-hosts.yml
- group: other
  href: https://artifacts.apis.io/picale-click/vendors/picale-click-vendors.yml
  title: ''
  type: Vendors
  url: vendors/picale-click-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://picale.click/login
- group: auth
  href: https://artifacts.apis.io/picale-click/security/picale-click-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picale-click-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picale.click/
- group: docs
  title: ''
  type: Documentation
  url: https://picale.click/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://picale.click/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picale.click/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picale.click/privacy
coverage:
  checked: '2026-11-21'
  detail: Main site returns HTML but no machine‑readable OpenAPI spec is available; GraphQL endpoint is auth‑required (401) and other spec attempts return 401.
  evidence:
  - status: 401
    url: https://picale.click/api/openapi.json
  - status: 401
    url: https://picale.click/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Pícale, offered by Rodtech Solutions, is a SaaS platform that enables users to create, schedule, and publish content across multiple social networks—including Facebook, Instagram, TikTok, YouTube, and LinkedIn—from a single interface. Leveraging AI-generated text, the service simplifies social media management for businesses and creators, providing a unified dashboard for planning and distribution. The platform is free to start, with optional paid features, and is accessible via web and Android applications.
image: https://picale.click/logotipo.png
layout: provider
modified: '2026-11-20'
name: Rodtech Solutions
nav: Providers
network: true
overview: 'Rodtech Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Software-as-a-Service, Content Publishing, Artificial Intelligence, and Marketing.


  Rodtech Solutions'' developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rodtech Solutions Domain Security
  slug: picale-click-domain-security
  summary_line: TLSv1.3
slug: picale-click
tags:
- Social Media
- Software-as-a-Service
- Content Publishing
- Artificial Intelligence
- Marketing
website: https://picale.click/
---
