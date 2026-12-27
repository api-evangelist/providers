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
- description: Mainframe productivity solutions API (TelTape, Superuser, Co‑Pilot, Speedview, zTrustfer)
  name: Cartagena API
  slug: cartagena-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cartagena/hosts/cartagena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartagena-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartagena/vendors/cartagena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartagena-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cartagena/security/cartagena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartagena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cartagena.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cartagena.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://cartagena.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://cartagena.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cartagena.com/terms-and-privacy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cartagena.com/terms-and-privacy/
- group: commercial
  href: https://artifacts.apis.io/cartagena/terms/cartagena-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cartagena-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/cartagena/data-license/cartagena-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cartagena-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: The provider's website offers HTML documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://cartagena.com/about-us/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cartagena Software Limited provides system productivity solutions for IBM z/OS mainframe environments. With over 25 years of experience, they offer a portfolio of tools such as TelTape, Superuser, Co‑Pilot, Speedview, and zTrustfer, enabling secure data transfer, tape migration, automation, and reporting. Their services include professional consulting, support, and partnerships with leading technology vendors, helping enterprises maximize value and minimize risk across global operations.
layout: provider
modified: '2026-10-07'
name: Cartagena
nav: Providers
network: true
overview: 'Cartagena is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mainframe, z/OS, Data Transfer, Tape Migration, and System Automation.


  Cartagena''s developer surface includes documentation, engineering blog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 13.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cartagena/cartagena-2026-11-03T123419.png
security:
- kind: domain-security
  name: Cartagena Domain Security
  slug: cartagena-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cartagena
tags:
- Mainframe
- z/OS
- Data Transfer
- Tape Migration
- System Automation
- Security Administration
- Report Management
website: https://cartagena.com/
---
