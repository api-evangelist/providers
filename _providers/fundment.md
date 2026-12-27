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
- description: Fundment offers a clean, modern RESTful API for wealth‑management platform features. Documentation is available at the Developers page.
  name: Fundment API
  slug: fundment-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fundment/hosts/fundment-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fundment-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fundment.com/en_gb/news-insights/news
- group: start
  title: ''
  type: Login
  url: https://login.fundment.com/fng/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.fundment.com/en_us/leadership
- group: auth
  href: https://artifacts.apis.io/fundment/security/fundment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fundment.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.fundment.com/en_gb/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fundment.com/en_gb/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundment.com/en_gb/privacy-policy
coverage:
  checked: '2026-12-02'
  detail: Developers page loads a JavaScript app with no machine‑readable spec; only HTML mentions the API.
  evidence:
  - status: 200
    url: https://www.fundment.com/en_gb/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Fundment provides a modern wealth‑management platform for advisory firms and institutions, offering end‑to‑end infrastructure for onboarding, portfolio construction, execution, reporting and client experience. Built on proprietary technology, the platform integrates custody, compliance and open developer tools, enabling firms to scale advice into action quickly and securely.
layout: provider
modified: '2026-12-02'
name: Fundment
nav: Providers
network: true
overview: 'Fundment is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Platform, Advisory, and Fintech.


  Fundment''s developer surface includes documentation and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundment/fundment-2026-12-08T211045.png
security:
- kind: domain-security
  name: Fundment Domain Security
  slug: fundment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fundment
tags:
- Company
- Wealth Management
- Platform
- Advisory
- Fintech
website: https://www.fundment.com
---
