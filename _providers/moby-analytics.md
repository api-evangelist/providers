---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/moby-analytics/rate-limits/moby-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moby-analytics-rate-limits.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mobyanalytics.com/trust
- group: other
  href: https://artifacts.apis.io/moby-analytics/hosts/moby-analytics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moby-analytics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/moby-analytics/security/moby-analytics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moby-analytics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moby-analytics/security/moby-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moby-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mobyanalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mobyanalytics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mobyanalytics.com/reference/limits
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mobyanalytics.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mobyanalytics.com/legal/legal-notice
coverage:
  checked: '2026-12-22'
  detail: Docs are public but no OpenAPI/AsyncAPI/GraphQL spec was found at known locations.
  evidence:
  - status: 404
    url: https://docs.mobyanalytics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Moby Analytics provides AI-powered tools for auditors and financial advisors, embedded directly into Excel. The platform automates audit testing, tie‑outs, and general‑ledger analysis, delivering clean, documented spreadsheets where every figure is traceable to its source. Backed by Y‑Combinator, the service aims to streamline compliance and financial reporting workflows with intelligent data residency and security features.
image: https://www.mobyanalytics.com/og-image.png
layout: provider
modified: '2026-12-21'
name: Moby Analytics
nav: Providers
network: true
overview: 'Moby Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Auditing, Finance, and Excel.


  Moby Analytics'' developer surface includes documentation, API reference, and 8 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 3
  name: Moby Analytics Rate Limits
  slug: moby-analytics-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 17.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 28.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moby Analytics Domain Security
  slug: moby-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Moby Analytics Trust Center
  slug: moby-analytics-trust-center
  summary_line: SOC 2, GDPR
slug: moby-analytics
tags:
- Company
- Artificial Intelligence
- Auditing
- Finance
- Excel
website: https://www.mobyanalytics.com/
---
