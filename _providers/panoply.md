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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://panoply.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://panoply.io/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://panoply.io
- group: docs
  title: ''
  type: Documentation
  url: https://panoply.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://panoply.io/docs/data-sources-introduction/
- group: commercial
  title: ''
  type: Pricing
  url: https://panoply.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://platform.panoply.io/#/signup
- group: operate
  title: ''
  type: Support
  url: https://panoply.io/company/contact/
- group: company
  title: ''
  type: Blog
  url: https://blog.panoply.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://panoply.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://panoply.io/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.panoply.io
- group: auth
  title: ''
  type: Compliance
  url: https://panoply.io/security/
- group: auth
  href: https://artifacts.apis.io/panoply/security/panoply-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/panoply-trust-center.yml
- group: design
  href: https://artifacts.apis.io/panoply/conformance/panoply-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panoply-conformance.yml
- group: auth
  href: https://artifacts.apis.io/panoply/security/panoply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panoply-domain-security.yml
- group: design
  href: https://artifacts.apis.io/panoply/lifecycle/panoply-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/panoply-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/panoply/changelog/panoply-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/panoply-changelog.yml
- group: agent
  href: https://artifacts.apis.io/panoply/llms/panoply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panoply-llms.txt
- group: commercial
  href: https://artifacts.apis.io/panoply/terms/panoply-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/panoply-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/panoply/privacy/panoply-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/panoply-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/panoply/data-license/panoply-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/panoply-data-license.yml
created: '2026-07-17'
description: Panoply is a managed cloud data warehouse and ELT (Extract, Load, Transform) platform that centralizes data from 100+ sources into a BigQuery- or Redshift-backed warehouse. It pairs pre-built SaaS connectors and a customizable Flex Connector with a SQL workbench, a code-free Query Builder, and in-platform dashboards, so startups and data teams get analytics-ready data without managing infrastructure. Panoply is a SQream company, backed by 500 Global, offering SOC 2 Type 2, HIPAA, GDPR, and FINRA compliance postures. Its programmable surface is the Flex Connector for ingesting external REST APIs; Panoply does not publish a first-party public REST management API or OpenAPI specification.
image: https://www.google.com/s2/favicons?domain=panoply.io&sz=128
layout: provider
modified: '2026-10-06'
name: Panoply
nav: Providers
network: true
overview: 'Panoply is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Warehouse, ELT, Data Integration, and Analytics.


  Panoply''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, changelog, and 15 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 27.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.45
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 54.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 28.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/panoply/panoply-2026-08-07T191340.png
security:
- kind: domain-security
  name: Panoply Domain Security
  slug: panoply-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Panoply Trust Center
  slug: panoply-trust-center
  summary_line: SOC 2 Type 2, HIPAA, GDPR, FINRA
slug: panoply
tags:
- Company
- Data Warehouse
- ELT
- Data Integration
- Analytics
- Cloud Data Platform
- Connectors
website: https://panoply.io
---
