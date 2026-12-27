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
- description: Toolkit API documentation for Pometry platform.
  name: Pometry Platform Toolkit
  slug: pometry-platform-toolkit
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.pometry.com/security/
- group: agent
  href: https://artifacts.apis.io/pometry/llms/pometry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pometry-llms.txt
- group: other
  href: https://artifacts.apis.io/pometry/hosts/pometry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pometry-hosts.yml
- group: other
  href: https://artifacts.apis.io/pometry/vendors/pometry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pometry-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.pometry.com/platform/register/
- group: auth
  title: ''
  type: Security
  url: https://www.pometry.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Pometry/Raphtory/releases
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pometry.com/v0.17/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pometry.com/v0.17/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/pometry/security/pometry-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pometry-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pometry/security/pometry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pometry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pometry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pometry.com/platform/toolkit/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pometry.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.pometry.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.pometry.com/insights/
- group: other
  href: https://artifacts.apis.io/pometry/privacy/pometry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pometry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pometry/compliance/pometry-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pometry-compliance.yml
created: '2026-10-24'
description: Pometry provides institutional intelligence solutions, offering a library of tools that model organizational data across finance, operations, and transformation initiatives. Their platform includes capabilities such as chat, explorer, toolkit, and memory, enabling enterprises to build live models of how their organization works and derive actionable insights for programme delivery, technology optimisation, financial reporting, and client intelligence.
image: https://www.pometry.com/assets-v5/og-pometry.jpg?v=4
layout: provider
modified: '2026-10-24'
name: Pometry
nav: Providers
network: true
overview: 'Pometry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Institutional-Intelligence, Analytics, Enterprise Software, and Platform.


  Pometry''s developer surface includes signup flow, changelog, API reference, getting-started guide, documentation, support, engineering blog, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 24.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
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
screenshot: https://apis.io/screenshots/pometry/pometry-2026-11-03T141404.png
security:
- kind: domain-security
  name: Pometry Domain Security
  slug: pometry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pometry Trust Center
  slug: pometry-trust-center
  summary_line: ISO 27001, GDPR
slug: pometry
tags:
- Company
- Institutional-Intelligence
- Analytics
- Enterprise Software
- Platform
website: https://www.pometry.com/
---
