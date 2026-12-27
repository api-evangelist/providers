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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/mertech/hosts/mertech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mertech-hosts.yml
- group: other
  href: https://artifacts.apis.io/mertech/vendors/mertech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mertech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mertech.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.mertech.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mertech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mertech.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.mertech.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mertech.com/
- group: auth
  href: https://artifacts.apis.io/mertech/security/mertech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mertech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mertech.com/
- group: commercial
  href: https://artifacts.apis.io/mertech/terms/mertech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mertech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mertech/privacy/mertech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mertech-privacy-policy.yml
coverage:
  checked: '2026-10-18'
  detail: Documentation at docs.mertech.com provides only HTML pages with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract files.
  evidence:
  - status: 200
    url: https://docs.mertech.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: Mertech Data Systems provides software and solutions for companies trapped in legacy applications, databases, and infrastructure, helping them modernize and migrate to cloud platforms. Their offerings include data migration, application modernization, and multi-protocol API services supporting REST, SOAP, JSON-RPC, Thrift, and gRPC.
layout: provider
modified: '2026-10-18'
name: Mertech Data Systems
nav: Providers
network: true
overview: 'Mertech Data Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Application Modernization, Database Migration, Reporting Tools, Web Services, and Data Flex.


  Mertech Data Systems'' developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.47
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 19.0
  previous_composite: 14.5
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
screenshot: https://apis.io/screenshots/mertech/mertech-2026-11-03T135510.png
security:
- kind: domain-security
  name: Mertech Data Systems Domain Security
  slug: mertech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mertech
tags:
- Application Modernization
- Database Migration
- Reporting Tools
- Web Services
- Data Flex
- Btrieve
website: https://mertech.com/
---
