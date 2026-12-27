---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: Soteris's policy scoring and rating integration API, which returns a per-policy profit score to an insurer's underwriting workflow in real time. Listed as a component on the Soteris service status pag
  name: Soteris Scoring API
  slug: soteris-scoring-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/soteris.co/trust/ial4tlhcvpiyhekidsgsh
- group: auth
  href: https://artifacts.apis.io/soteris/security/soteris-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/soteris-trust-center.yml
- group: design
  href: https://artifacts.apis.io/soteris/lifecycle/soteris-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soteris-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soteris/conformance/soteris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soteris-conformance.yml
- group: other
  href: https://artifacts.apis.io/soteris/hosts/soteris-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soteris-hosts.yml
- group: other
  href: https://artifacts.apis.io/soteris/vendors/soteris-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soteris-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soteris/security/soteris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soteris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soteris.ai/
- group: start
  title: ''
  type: Login
  url: https://app.soteris.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soteris.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://soteris.ai/news/product-launch/
- group: operate
  title: ''
  type: Contact
  url: https://soteris.ai/contact/
- group: other
  title: ''
  type: Subprocessors
  url: https://app.vanta.com/soteris.co/trust/ial4tlhcvpiyhekidsgsh/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://soteris.ai/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Soteris runs a live Scoring API (listed on its own status page and described as "Under 250ms via API") but publishes no reference, base URL or contract; soteris.ai offers only a "Talk to us" contact form and a customer-portal login at app.soteris.ai.
  evidence:
  - status: 200
    url: https://soteris.ai/status/
  - status: 200
    url: https://soteris.ai/contact/
  - status: 200
    url: https://app.soteris.ai/
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Soteris is a YC-backed machine learning company for the property and casualty (P&C) insurance industry, headquartered in Richmond, Virginia. Its purpose-built AI predicts the profit contribution of each individual policy before it is bound and on renewal, helping carriers and MGAs grow EBITDA and fix loss ratios without changes to rates, forms or filings. Scoring is delivered inside the insurer's workflow via an API (stated as under 250ms), alongside a customer portal and file uploads; API documentation is not public and access is arranged through the company.
image: https://soteris.ai/assets/og-default.png
layout: provider
modified: '2026-12-23'
name: Soteris
nav: Providers
network: true
overview: Soteris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property and Casualty, Artificial Intelligence, Loss Ratio, and EBITDA.
plans:
- name: Soteris Plans Pricing
  plan_count: 0
  slug: soteris-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Soteris Rate Limits
  slug: soteris-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soteris Domain Security
  slug: soteris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Soteris Trust Center
  slug: soteris-trust-center
  summary_line: SOC 2 Type 2
slug: soteris
tags:
- Property and Casualty
- Artificial Intelligence
- Loss Ratio
- EBITDA
website: https://soteris.ai/
---
