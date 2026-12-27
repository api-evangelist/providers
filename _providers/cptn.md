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
- group: other
  href: https://artifacts.apis.io/cptn/hosts/cptn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cptn-hosts.yml
- group: other
  href: https://artifacts.apis.io/cptn/vendors/cptn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cptn-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cptn/security/cptn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cptn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cptn.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cptn.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cptn.io/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/ZGFyzhDjZ2
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cptn-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cptn.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cptn.io/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://cptn.io/cookie_policy
- group: commercial
  href: https://artifacts.apis.io/cptn/terms/cptn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cptn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cptn/privacy/cptn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cptn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cptn/eligibility/cptn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cptn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cptn/data-license/cptn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cptn-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: Documentation pages are rendered via Docusaurus JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.cptn.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-19'
description: DevRaven provides an open‑source integration and data platform that enables users to build, deploy, and manage data processing pipelines quickly. The platform offers a visual editor, supports JavaScript transformations, and includes a library of ready‑to‑use apps for connecting to cloud services, data warehouses, and messaging systems. It features built‑in security key rotation, CORS configuration, and optional single‑sign‑on. DevRaven is MIT‑licensed, community‑driven, and aims to simplify complex integrations without requiring separate message queues or serverless functions.
image: https://www.cptn.io/images/og-image.png?v=3
layout: provider
modified: '2026-10-19'
name: DevRaven
nav: Providers
network: true
overview: 'DevRaven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Open Source, Data Pipeline, and Automation.


  DevRaven''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.24
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cptn/cptn-2026-11-03T125502.png
security:
- kind: domain-security
  name: DevRaven Domain Security
  slug: cptn-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cptn
tags:
- Company
- Integration
- Open Source
- Data Pipeline
- Automation
website: https://cptn.io/
---
