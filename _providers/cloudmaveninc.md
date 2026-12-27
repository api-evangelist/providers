---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Cloud Maven API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-10-20); not the provider''s own document.'
  name: Cloud Maven API
  slug: cloudmaveninc-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/cloudmaveninc/capabilities/cloudmaveninc-capability-edges.yml
  title: Cloud Maven Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudmaveninc-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/cloudmaveninc/rules/cloudmaveninc-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudmaveninc-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudmaveninc/json-ld/cloudmaveninc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudmaveninc-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudmaveninc/vocabulary/cloudmaveninc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudmaveninc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cloudmaveninc/data-model/cloudmaveninc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudmaveninc-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cloudmaveninc/changelog/cloudmaveninc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudmaveninc-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cloudmaveninc/authentication/cloudmaveninc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudmaveninc-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudmaveninc/conformance/cloudmaveninc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudmaveninc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudmaveninc/llms/cloudmaveninc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudmaveninc-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudmaveninc/hosts/cloudmaveninc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudmaveninc-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudmaveninc/vendors/cloudmaveninc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudmaveninc-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cloudmaveninc.com/resources/news
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudmaveninc.com/cmengage-hub/getting-started
- group: auth
  href: https://artifacts.apis.io/cloudmaveninc/security/cloudmaveninc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudmaveninc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudmaveninc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudmaveninc.com/suites/cmdocs
- group: company
  title: ''
  type: Blog
  url: https://cloudmaveninc.com/resources/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudmaveninc.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudmaveninc.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/cloudmaveninc/terms/cloudmaveninc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudmaveninc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudmaveninc/privacy/cloudmaveninc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudmaveninc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudmaveninc/eligibility/cloudmaveninc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudmaveninc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudmaveninc/ai-preferences/cloudmaveninc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudmaveninc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudmaveninc/data-license/cloudmaveninc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudmaveninc-data-license.yml
created: '2026-10-20'
description: Cloud Maven Inc automates Salesforce for lending, verification, compliance, payments, and more. It provides an all‑in‑one automation platform that helps teams close faster and work smarter, integrating with Salesforce to streamline loan origination, document verification, compliance checks, and payment processing across financial services.
json_schemas:
- name: PostOauth2V1TokensBearerResponse
  property_count: 5
  slug: cloudmaveninc-post-oauth2-v1-tokens-bearer-response
- name: PostServicesDataV570SobjectsBankconnectBankVerificationCHttp
  property_count: 9
  slug: cloudmaveninc-post-services-data-v570-sobjects-bankconnect-bank-verification-chttp
- name: PostV3CompanyCompanyidAccountRequest
  property_count: 4
  slug: cloudmaveninc-post-v3-company-companyid-account-request
- name: PostV3CompanyCompanyidCustomerRequest
  property_count: 5
  slug: cloudmaveninc-post-v3-company-companyid-customer-request
- name: PostV3CompanyCompanyidInvoiceRequest
  property_count: 4
  slug: cloudmaveninc-post-v3-company-companyid-invoice-request
- name: PostV3CompanyRealmidJournalentryRequest
  property_count: 3
  slug: cloudmaveninc-post-v3-company-realmid-journalentry-request
jsonld:
- class_count: 18
  name: Cloudmaveninc Context
  property_count: 42
  slug: cloudmaveninc-context
layout: provider
modified: '2026-10-20'
name: Cloud Maven
nav: Providers
network: true
overview: 'Cloud Maven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Salesforce, Fintech, and Lending.


  The Cloud Maven catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloud Maven''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, and 19 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Cloud Maven API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 1
  slug: cloudmaveninc-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudmaveninc/cloudmaveninc-2026-11-03T124527.png
security:
- kind: authentication
  name: Cloud Maven Authentication
  slug: cloudmaveninc-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloud Maven Domain Security
  slug: cloudmaveninc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloudmaveninc
tags:
- Company
- Automation
- Salesforce
- Fintech
- Lending
website: https://cloudmaveninc.com/
---
