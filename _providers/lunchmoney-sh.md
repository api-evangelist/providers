---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only API for personal finance data, documented at the Lunch Money developers site.
  name: Lunch Money API
  slug: lunch-money-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/lunchmoney-sh/rate-limits/lunchmoney-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lunchmoney-sh-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/lunchmoney-sh/authentication/lunchmoney-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lunchmoney-sh-authentication.yml
- group: other
  href: https://artifacts.apis.io/lunchmoney-sh/hosts/lunchmoney-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lunchmoney-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/lunchmoney-sh/vendors/lunchmoney-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lunchmoney-sh-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://lunchmoney.sh/security
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lunchmoney.app/getting-started
- group: auth
  href: https://artifacts.apis.io/lunchmoney-sh/security/lunchmoney-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lunchmoney-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lunchmoney-sh/security/lunchmoney-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lunchmoney-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lunchmoney.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://my.lunchmoney.app/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lunchmoney.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lunchmoney.sh/privacy
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.lunchmoney.app/openapi.json
  - status: 404
    url: https://api.lunchmoney.sh/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lunch Money provides a personal finance management platform that helps users track spending, budgets, and bills. The unofficial Lunch Money AI Plugin enables AI agents to query financial data in a read‑only manner, offering insights into cash accounts, expenses, and recurring payments. While not affiliated with the official Lunch Money service, it demonstrates how financial APIs can be integrated with AI tools for budgeting assistance and expense analysis.
image: https://lunchmoney.sh/social-card.png?v=20260915
layout: provider
modified: '2026-11-17'
name: Lunch Money
nav: Providers
network: true
overview: 'Lunch Money is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Personal Finance, AI Integration, Budgeting, and Open Source.


  Lunch Money''s developer surface includes authentication, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: Lunch Money Rate Limits
  slug: lunchmoney-sh-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lunchmoney-sh/lunchmoney-sh-2026-12-08T225538.png
security:
- kind: authentication
  name: Lunch Money Authentication
  slug: lunchmoney-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lunch Money Domain Security
  slug: lunchmoney-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lunch Money Vulnerability Disclosure
  slug: lunchmoney-sh-vulnerability-disclosure
  summary_line: no policy recorded
slug: lunchmoney-sh
tags:
- Finance
- Personal Finance
- AI Integration
- Budgeting
- Open Source
website: https://lunchmoney.sh/
---
