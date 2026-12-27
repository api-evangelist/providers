---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
- description: Pepperi provides a unified B2B commerce platform with resources for items, accounts, transactions and more as documented in the developer portal.
  name: Pepperi API
  slug: pepperi-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.pepperi.com/security
- group: other
  href: https://artifacts.apis.io/pepperi/hosts/pepperi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pepperi-hosts.yml
- group: other
  href: https://artifacts.apis.io/pepperi/vendors/pepperi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pepperi-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pepperi.com/
- group: auth
  title: ''
  type: Security
  url: https://www.pepperi.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pepperi.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/pepperi/security/pepperi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pepperi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pepperi/security/pepperi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepperi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pepperi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pepperi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.pepperi.com/first-steps/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.pepperi.com/api-reference/
- group: company
  title: ''
  type: Blog
  url: https://www.pepperi.com/blog/
- group: other
  href: https://artifacts.apis.io/pepperi/privacy/pepperi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pepperi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pepperi/compliance/pepperi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pepperi-compliance.yml
coverage:
  checked: '2026-10-27'
  detail: Developer portal pages render via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.pepperi.com/api-reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Pepperi provides a unified B2B commerce platform that enables companies to plan, execute, and analyze their sales across channels. The solution offers mobile sales automation, e‑commerce, order management, and analytics, helping retailers and brands streamline B2B transactions and improve operational efficiency.
image: https://www.pepperi.com/wp-content/uploads/2023/10/pepperi-favicon_2x-transparent.png
layout: provider
modified: '2026-10-27'
name: Pepperi
nav: Providers
network: true
overview: 'Pepperi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Commerce, Retail, and Automation.


  Pepperi''s developer surface includes documentation, API reference, engineering blog, and 12 more developer resources.'
plans:
- name: Pepperi Plans Pricing
  plan_count: 0
  slug: pepperi-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Pepperi Rate Limits
  slug: pepperi-rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.56
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 52.4
  previous_composite: 26.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pepperi/pepperi-2026-11-03T141120.png
security:
- kind: authentication
  name: Pepperi Authentication
  slug: pepperi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pepperi Domain Security
  slug: pepperi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pepperi Trust Center
  slug: pepperi-trust-center
  summary_line: ISO 27001
slug: pepperi
tags:
- Company
- B2B
- Commerce
- Retail
- Automation
website: https://pepperi.com/
---
