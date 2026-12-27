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
    auth_clarity: bearer
    cli: half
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
    operation_distinctiveness: false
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
  score: 16.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Replicated's vendor integration, allowing management of applications and licenses.
  name: Replicated Vendor API
  slug: replicated-vendor-api
- baseURL: https://api.replicated.com
  baseurl_source: declared
  description: Replicated, Inc. API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Replicated, Inc. API
  slug: replicated-inc-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/replicated-inc/plans/replicated-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replicated-inc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/replicated-inc/rules/replicated-inc-rules.yml
  title: ''
  type: Spectral
  url: rules/replicated-inc-rules.yml
- group: design
  href: https://artifacts.apis.io/replicated-inc/json-ld/replicated-inc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/replicated-inc-context.jsonld
- group: design
  href: https://artifacts.apis.io/replicated-inc/vocabulary/replicated-inc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/replicated-inc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/replicated-inc/data-model/replicated-inc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replicated-inc-data-model.yml
- group: build
  href: https://artifacts.apis.io/replicated-inc/cli/replicated-inc-cli.yml
  title: ''
  type: CLI
  url: cli/replicated-inc-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.replicated.com/security
- group: design
  href: https://artifacts.apis.io/replicated-inc/conformance/replicated-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replicated-inc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/replicated-inc/llms/replicated-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/replicated-inc-llms.txt
- group: auth
  href: https://artifacts.apis.io/replicated-inc/well-known/replicated-inc-vendor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replicated-inc-vendor-security.txt
- group: auth
  href: https://artifacts.apis.io/replicated-inc/well-known/replicated-inc-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replicated-inc-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/replicated-inc/well-known/replicated-inc-replicated-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replicated-inc-replicated-security.txt
- group: auth
  href: https://artifacts.apis.io/replicated-inc/well-known/replicated-inc-get-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replicated-inc-get-security.txt
- group: auth
  href: https://artifacts.apis.io/replicated-inc/well-known/replicated-inc-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replicated-inc-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/replicated-inc/well-known/replicated-inc-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/replicated-inc-api-security.txt
- group: agent
  href: https://artifacts.apis.io/replicated-inc/well-known/replicated-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/replicated-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/replicated-inc/hosts/replicated-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replicated-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/replicated-inc/vendors/replicated-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/replicated-inc-vendors.yml
- group: build
  href: https://artifacts.apis.io/replicated-inc/packages/replicated-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/replicated-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/replicated-inc/packages/replicated-inc-packages.yml
  title: ''
  type: Packages
  url: packages/replicated-inc-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.replicated.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replicated.com/
- group: auth
  title: ''
  type: Security
  url: https://www.replicated.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.replicated.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replicatedhq
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.replicated.com/release-notes/rn-whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://docs.replicated.com/reference/vendor-api-using
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.replicated.com/vendor/quick-start
- group: auth
  href: https://artifacts.apis.io/replicated-inc/security/replicated-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/replicated-inc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/replicated-inc/security/replicated-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/replicated-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/replicated-inc/security/replicated-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replicated-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.replicated.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.replicated.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.replicated.com/develop
- group: commercial
  title: ''
  type: Pricing
  url: https://www.replicated.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.replicated.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.replicated.com/support
coverage:
  checked: '2026-11-30'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://docs.replicated.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Replicated, Inc. provides a platform for self‑hosting software, enabling enterprises to distribute, manage, and update applications across on‑premises, air‑gapped, and cloud environments. The company offers tools for building, deploying, and operating software with robust security, licensing, and analytics, targeting developers and IT teams seeking full control over their software lifecycle. Founded in 2018 and backed by Boldstart Ventures, Replicated serves customers across various industries, delivering a seamless experience for both SaaS and traditional software products.
image: https://www.replicated.com/logo.png
json_schemas:
- name: GetApiV1IntegrationMockDataResponse
  property_count: 6
  slug: replicated-inc-get-api-v1-integration-mock-data-response
- name: GetAppInfoResponse
  property_count: 10
  slug: replicated-inc-get-app-info-response
- name: GetLicenseFieldsFieldnameResponse
  property_count: 6
  slug: replicated-inc-get-license-fields-fieldname-response
- name: GetLicenseFieldsResponse
  property_count: 2
  slug: replicated-inc-get-license-fields-response
- name: GetLicenseInfoResponse
  property_count: 9
  slug: replicated-inc-get-license-info-response
- name: PostApiV1IntegrationMockDataRequest
  property_count: 5
  slug: replicated-inc-post-api-v1-integration-mock-data-request
jsonld:
- class_count: 21
  name: Replicated Inc Context
  property_count: 34
  slug: replicated-inc-context
layout: provider
modified: '2026-11-30'
name: Replicated, Inc.
nav: Providers
network: true
overview: 'Replicated, Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Self-Hosting, Enterprise, Software Distribution, DevOps, and Cloud-Native.


  The Replicated, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Replicated, Inc.''s developer surface includes CLI, changelog, API reference, getting-started guide, documentation, pricing, engineering blog, and 30 more developer resources.'
plans:
- name: Replicated, Inc. Plans Pricing
  plan_count: 3
  slug: replicated-inc-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Replicated, Inc. API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 4
  slug: replicated-inc-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 47.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Replicated, Inc. Domain Security
  slug: replicated-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Replicated, Inc. Vulnerability Disclosure
  slug: replicated-inc-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Replicated, Inc. Trust Center
  slug: replicated-inc-trust-center
  summary_line: SOC 2
slug: replicated-inc
tags:
- Self-Hosting
- Enterprise
- Software Distribution
- DevOps
- Cloud-Native
website: https://www.replicated.com
---
