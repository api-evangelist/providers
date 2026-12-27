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
- description: Read‑only access to AiSeek's verified changes, calendar, markets and macro figures, and your own follows and alerts.
  name: AiSeek API
  slug: aiseek-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/aiseek-dev/llms/aiseek-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiseek-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/aiseek-dev/hosts/aiseek-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiseek-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiseek-dev/vendors/aiseek-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiseek-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aiseek.dev/
- group: start
  title: ''
  type: Login
  url: https://aiseek.dev/en/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YOLOW92
- group: operate
  title: ''
  type: ChangeLog
  url: https://aiseek.dev/en/changelog
- group: auth
  href: https://artifacts.apis.io/aiseek-dev/security/aiseek-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiseek-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiseek.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aiseek.dev/en/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://aiseek.dev/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiseek.dev/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiseek.dev/en/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://aiseek.dev/en/about
- group: operate
  title: ''
  type: Support
  url: https://aiseek.dev/en/contact
- group: commercial
  href: https://artifacts.apis.io/aiseek-dev/terms/aiseek-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiseek-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiseek-dev/privacy/aiseek-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiseek-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiseek-dev/eligibility/aiseek-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiseek-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aiseek-dev/ai-preferences/aiseek-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aiseek-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aiseek-dev/data-license/aiseek-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiseek-dev-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Developer portal provides HTML docs but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://aiseek.dev/en/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AiSeek provides a platform that aggregates and visualizes economic and market data, offering real‑time dashboards, forecasts, and analytical tools for investors, analysts, and businesses to track macro‑economic indicators, financial markets, and industry trends across the globe.
image: https://aiseek.dev/brand/og.png
layout: provider
modified: '2026-11-01'
name: AiSeek
nav: Providers
network: true
overview: 'AiSeek is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Finance, Analytics, Dashboards, and Markets.


  AiSeek''s developer surface includes changelog, pricing, documentation, support, and 16 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 25.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiseek-dev/aiseek-dev-2026-12-08T092428.png
security:
- kind: domain-security
  name: AiSeek Domain Security
  slug: aiseek-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aiseek-dev
tags:
- Data
- Finance
- Analytics
- Dashboards
- Markets
website: https://aiseek.dev/
---
