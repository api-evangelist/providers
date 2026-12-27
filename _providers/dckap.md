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
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: DCKAP Integrator API provides integration capabilities for ERP and eCommerce platforms, as documented in the DCKAP Integrator documentation.
  name: Integrator API
  slug: integrator-api
- baseURL: https://integrator.dckap.com
  baseurl_source: declared
  description: 'DCKAP API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-10-20); not the provider''s own document.'
  name: DCKAP API
  slug: dckap-api
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/dckap/well-known/dckap-dckapintegrator-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dckap-dckapintegrator-security.txt
- group: commercial
  href: https://artifacts.apis.io/dckap/plans/dckap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dckap-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dckap/rules/dckap-rules.yml
  title: ''
  type: Spectral
  url: rules/dckap-rules.yml
- group: design
  href: https://artifacts.apis.io/dckap/json-ld/dckap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dckap-context.jsonld
- group: design
  href: https://artifacts.apis.io/dckap/vocabulary/dckap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dckap-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dckap/data-model/dckap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dckap-data-model.yml
- group: operate
  href: https://artifacts.apis.io/dckap/changelog/dckap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dckap-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dckap.com/
- group: auth
  href: https://artifacts.apis.io/dckap/authentication/dckap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dckap-authentication.yml
- group: design
  href: https://artifacts.apis.io/dckap/conformance/dckap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dckap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dckap/well-known/dckap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dckap-well-known.yml
- group: other
  href: https://artifacts.apis.io/dckap/hosts/dckap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dckap-hosts.yml
- group: other
  href: https://artifacts.apis.io/dckap/vendors/dckap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dckap-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dckap.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://dckapintegrator.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dckap.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.dckap.com/others/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dckap.com/getting-started/quick-start-guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dckap
- group: auth
  href: https://artifacts.apis.io/dckap/security/dckap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dckap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dckap/security/dckap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dckap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dckap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dckap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.dckap.com/
- group: company
  title: ''
  type: Blog
  url: https://www.dckap.com/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://docs.dckap.com/others/product-roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dckap.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.dckap.com/demo/
- group: operate
  title: ''
  type: Support
  url: https://docs.dckap.com/user-guide/contact-support/
- group: commercial
  href: https://artifacts.apis.io/dckap/terms/dckap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dckap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dckap/privacy/dckap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dckap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dckap/eligibility/dckap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dckap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dckap/data-license/dckap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dckap-data-license.yml
created: '2026-10-20'
description: DCKAP provides ERP integration solutions for distributors and manufacturers, offering platform‑agnostic connectors to sync systems with major ERPs such as NetSuite, SAP, Microsoft Dynamics, and more. Their services include the DCKAP Integrator, DCKAP EDI, and custom data integration across ecommerce, CRM, and ERP platforms, helping businesses streamline operations and improve data flow.
image: https://www.dckap.com/wp-content/uploads/2024/03/DCKAP-Integrator.png
json_schemas:
- name: GetApiTemplatesGetAllResponse
  property_count: 7
  slug: dckap-get-api-templates-get-all-response
- name: GetWorkspaceProjectidApiCredentialsGetAllResponse
  property_count: 12
  slug: dckap-get-workspace-projectid-api-credentials-get-all-response
- name: PostApiProjectsCreateRequest
  property_count: 4
  slug: dckap-post-api-projects-create-request
- name: PostApiProjectsUpdateIdRequest
  property_count: 4
  slug: dckap-post-api-projects-update-id-request
- name: PostWorkspaceProjectidApiSettingsUpdateRequest
  property_count: 4
  slug: dckap-post-workspace-projectid-api-settings-update-request
- name: PostWorkspaceProjectidImportTemplateTemplateidRequest
  property_count: 4
  slug: dckap-post-workspace-projectid-import-template-templateid-request
jsonld:
- class_count: 17
  name: Dckap Context
  property_count: 28
  slug: dckap-context
layout: provider
modified: '2026-10-20'
name: DCKAP
nav: Providers
network: true
overview: 'DCKAP is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, ERP, E-Commerce, and Data Sync.


  The DCKAP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DCKAP''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: DCKAP Plans Pricing
  plan_count: 1
  slug: dckap-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: DCKAP API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: dckap-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 48.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.25
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 48.8
    discoverability: 67.9
    operational_transparency: 47.6
  previous_composite: 50.3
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dckap/dckap-2026-11-03T130347.png
security:
- kind: authentication
  name: DCKAP Authentication
  slug: dckap-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DCKAP Domain Security
  slug: dckap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DCKAP Trust Center
  slug: dckap-trust-center
  summary_line: SOC 2
slug: dckap
tags:
- Company
- Integration
- ERP
- E-Commerce
- Data Sync
website: https://dckap.com/
---
