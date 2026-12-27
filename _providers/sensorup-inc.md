---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SensorUp provides GraphQL and MCP APIs for emissions management, asset tracking, and industrial IoT data integration.
  name: SensorUp Solutions API
  slug: sensorup-solutions-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.sensorup.com/security/
- group: auth
  href: https://artifacts.apis.io/sensorup-inc/authentication/sensorup-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sensorup-inc-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sensorup-inc/llms/sensorup-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensorup-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/sensorup-inc/well-known/sensorup-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sensorup-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/sensorup-inc/hosts/sensorup-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sensorup-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/sensorup-inc/vendors/sensorup-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sensorup-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sensorup.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.sensorup.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensorup.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sensorup.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sensorup.com/releases/2026-06-16
- group: company
  title: ''
  type: Blog
  url: https://www.sensorup.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sensorup.com/use-sensorup/getting-started/platform-overview
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sensorup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SensorUp
- group: auth
  href: https://artifacts.apis.io/sensorup-inc/security/sensorup-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sensorup-inc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sensorup-inc/security/sensorup-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensorup-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.sensorup.com
- group: commercial
  href: https://artifacts.apis.io/sensorup-inc/terms/sensorup-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sensorup-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sensorup-inc/privacy/sensorup-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensorup-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sensorup-inc/compliance/sensorup-inc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sensorup-inc-compliance.yml
- group: other
  href: https://artifacts.apis.io/sensorup-inc/eligibility/sensorup-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sensorup-inc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sensorup-inc/data-license/sensorup-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sensorup-inc-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: GraphQL API requires POST introspection which is blocked by provider documentation.
  evidence:
  - status: 200
    url: https://docs.sensorup.com/api/graphql/overview
  reason: partner-login
  state: gated
created: '2026-10-23'
description: SensorUp provides an industrial IoT platform that enables heavy industry teams to manage governed records, shape tools, and integrate sensor data across assets. The platform offers a unified data model, real‑time analytics, and secure APIs for device onboarding, data ingestion, and asset management, helping manufacturers accelerate digital transformation and operational efficiency.
image: https://www.sensorup.com/og-default.png
layout: provider
modified: '2026-10-23'
name: SensorUp Inc.
nav: Providers
network: true
overview: 'SensorUp Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Industrial, Data Platform, and Manufacturing.


  SensorUp Inc.''s developer surface includes authentication, changelog, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 26.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensorup-inc/sensorup-inc-2026-11-03T143034.png
security:
- kind: authentication
  name: SensorUp Inc. Authentication
  slug: sensorup-inc-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: SensorUp Inc. Domain Security
  slug: sensorup-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SensorUp Inc. Trust Center
  slug: sensorup-inc-trust-center
  summary_line: SOC 2, ISO 27001
slug: sensorup-inc
tags:
- Company
- IoT
- Industrial
- Data Platform
- Manufacturing
website: http://www.sensorup.com
---
