---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.engineyard.com
  baseurl_source: declared
  description: Engine Yard API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Engine Yard API
  slug: engineyard-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/engineyard/plans/engineyard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engineyard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/engineyard/rules/engineyard-rules.yml
  title: ''
  type: Spectral
  url: rules/engineyard-rules.yml
- group: design
  href: https://artifacts.apis.io/engineyard/json-ld/engineyard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/engineyard-context.jsonld
- group: design
  href: https://artifacts.apis.io/engineyard/vocabulary/engineyard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/engineyard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/engineyard/data-model/engineyard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/engineyard-data-model.yml
- group: design
  href: https://artifacts.apis.io/engineyard/conformance/engineyard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/engineyard-conformance.yml
- group: other
  href: https://artifacts.apis.io/engineyard/hosts/engineyard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engineyard-hosts.yml
- group: other
  href: https://artifacts.apis.io/engineyard/vendors/engineyard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engineyard-vendors.yml
- group: build
  href: https://artifacts.apis.io/engineyard/packages/engineyard-packages.yml
  title: ''
  type: SDKs
  url: packages/engineyard-packages.yml
- group: build
  href: https://artifacts.apis.io/engineyard/packages/engineyard-packages.yml
  title: ''
  type: Packages
  url: packages/engineyard-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.engineyard.com/policies/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.engineyard.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.engineyard.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.engineyard.com/policies/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.engineyard.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://login.engineyard.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.engineyard.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.engineyard.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/engineyard
- group: auth
  href: https://artifacts.apis.io/engineyard/security/engineyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engineyard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.engineyard.com
created: '2026-12-01'
description: Engine Yard provides a Platform as a Service (PaaS) for deploying, scaling, and managing applications on AWS. They offer professional services, database support, and a suite of tools such as DevSpaces, CloudFix, ScaleArc, and CodeFix. The company emphasizes automated upgrades, cost optimization, and 24/7 support, targeting technical founders and enterprises seeking reliable cloud hosting solutions.
image: https://www.engineyard.com/wp-content/uploads/2021/10/homepage.jpg
json_schemas:
- name: GetAlertsAlertResponse
  property_count: 16
  slug: engineyard-get-alerts-alert-response
- name: GetApplicationsApplicationKeypairsResponse
  property_count: 8
  slug: engineyard-get-applications-application-keypairs-response
- name: GetEnvironmentsEnvironmentidKeypairsResponse
  property_count: 8
  slug: engineyard-get-environments-environmentid-keypairs-response
- name: PostDatabaseServersDatabaseserveridAlertsResponse
  property_count: 16
  slug: engineyard-post-database-servers-databaseserverid-alerts-response
- name: PostServersServeridAlertsResponse
  property_count: 16
  slug: engineyard-post-servers-serverid-alerts-response
- name: PutAlertsAlertidResponse
  property_count: 16
  slug: engineyard-put-alerts-alertid-response
jsonld:
- class_count: 81
  name: Engineyard Context
  property_count: 72
  slug: engineyard-context
layout: provider
modified: '2026-12-01'
name: Engine Yard
nav: Providers
network: true
overview: 'Engine Yard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform-as-a-Service, Cloud Hosting, DevOps, and Amazon Web Services.


  The Engine Yard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Engine Yard''s developer surface includes support, pricing, engineering blog, documentation, and 17 more developer resources.'
plans:
- name: Engine Yard Plans Pricing
  plan_count: 3
  slug: engineyard-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Engine Yard API Rules
  rule_count: 40
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 5
  slug: engineyard-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 36.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 35.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Engine Yard Domain Security
  slug: engineyard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: engineyard
tags:
- Company
- Platform-as-a-Service
- Cloud Hosting
- DevOps
- Amazon Web Services
website: https://www.engineyard.com
---
