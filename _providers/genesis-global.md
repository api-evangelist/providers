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
- group: agent
  href: https://artifacts.apis.io/genesis-global/llms/genesis-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genesis-global-llms.txt
- group: other
  href: https://artifacts.apis.io/genesis-global/hosts/genesis-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genesis-global-hosts.yml
- group: other
  href: https://artifacts.apis.io/genesis-global/vendors/genesis-global-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genesis-global-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genesis.global/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.genesis.global/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genesis.global/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://genesis.global/about/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://genesis.global/platform/developer-portal/
- group: company
  title: ''
  type: Blog
  url: https://genesis.global/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genesis.global/
- group: auth
  href: https://artifacts.apis.io/genesis-global/security/genesis-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesis-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genesis.global/
- group: commercial
  href: https://artifacts.apis.io/genesis-global/terms/genesis-global-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genesis-global-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genesis-global/privacy/genesis-global-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genesis-global-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genesis-global/eligibility/genesis-global-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genesis-global-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/genesis-global/ai-preferences/genesis-global-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/genesis-global-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/genesis-global/data-license/genesis-global-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/genesis-global-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.genesis.global/mcp
  - status: 200
    url: https://genesis.global/
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Genesis Global provides a platform that enables financial institutions to build high‑performance, resilient and secure applications for capital‑markets workflows. It combines preferred AI with reusable components to support single‑dealer platforms, institutional middle‑office, sales‑trader, primary‑markets trading, order and trade management, electronic trading venues and reporting/reconciliation. The platform offers developer resources, a launchpad and certification through its Genesis Academy.
image: https://genesis.global/wp-content/uploads/2025/05/Homepage.png
layout: provider
modified: '2026-10-25'
name: Genesis
nav: Providers
network: true
overview: 'Genesis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Architecture, Capital Markets, Financial Institutions, Developer Portal, and Trading Platforms.


  Genesis'' developer surface includes support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 20.6
      score: 17.5
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genesis-global/genesis-global-2026-11-03T132554.png
security:
- kind: domain-security
  name: Genesis Domain Security
  slug: genesis-global-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: genesis-global
tags:
- AI Architecture
- Capital Markets
- Financial Institutions
- Developer Portal
- Trading Platforms
- Middle Office
- Electronic Trading
website: https://genesis.global/
---
