---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-12'
api_count: 1
apis:
- baseURL: https://app.icypeas.com
  baseurl_source: declared
  description: Icypeas API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: Icypeas API
  slug: icypeas-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Icypeas Com Webhooks
  slug: icypeas-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/icypeas-com/rate-limits/icypeas-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/icypeas-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/icypeas-com/plans/icypeas-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icypeas-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/icypeas-com/rules/icypeas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/icypeas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/icypeas-com/json-ld/icypeas-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/icypeas-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/icypeas-com/vocabulary/icypeas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/icypeas-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/icypeas-com/asyncapi/icypeas-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/icypeas-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/icypeas-com/data-model/icypeas-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/icypeas-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/icypeas-com/changelog/icypeas-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/icypeas-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/icypeas-com/conventions/icypeas-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/icypeas-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.icypeas.com/security
- group: auth
  href: https://artifacts.apis.io/icypeas-com/authentication/icypeas-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/icypeas-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/icypeas-com/conformance/icypeas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/icypeas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/icypeas-com/llms/icypeas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icypeas-com-llms.txt
- group: other
  href: https://artifacts.apis.io/icypeas-com/hosts/icypeas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icypeas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/icypeas-com/vendors/icypeas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icypeas-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.icypeas.com/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.icypeas.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icypeas.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.icypeas.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/icypeas
- group: company
  title: ''
  type: Blog
  url: https://www.icypeas.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://api-doc.icypeas.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.icypeas.com/reference/phone-search
- group: auth
  href: https://artifacts.apis.io/icypeas-com/security/icypeas-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/icypeas-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/icypeas-com/security/icypeas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icypeas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.icypeas.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-doc.icypeas.com/openapi.json
created: '2026-12-09'
description: Icypeas provides a B2B email finder, verification and enrichment API that helps teams locate professional email addresses, verify their validity, and enrich lead data with accurate contact information and LinkedIn profiles. The service offers fast API access, scalable credit packages, and integrates with popular sales and marketing tools to improve outreach efficiency and data quality.
image: https://www.icypeas.com/images/681097583ed661c9fa719732_opengraph.png
json_schemas:
- name: PostApiAActionsSubscriptionInformationResponse
  property_count: 1
  slug: icypeas-com-post-api-aactions-subscription-information-response
- name: PostApiBulkSearchRequest
  property_count: 3
  slug: icypeas-com-post-api-bulk-search-request
- name: PostApiBulkSingleSearchsReadRequest
  property_count: 3
  slug: icypeas-com-post-api-bulk-single-searchs-read-request
- name: PostApiEmailSearchRequest
  property_count: 3
  slug: icypeas-com-post-api-email-search-request
- name: PostApiFindPeopleCountResponse
  property_count: 2
  slug: icypeas-com-post-api-find-people-count-response
- name: PostApiFindPeopleResponse
  property_count: 2
  slug: icypeas-com-post-api-find-people-response
jsonld:
- class_count: 15
  name: Icypeas Com Context
  property_count: 13
  slug: icypeas-com-context
layout: provider
modified: '2026-12-09'
name: Icypeas
nav: Providers
network: true
overview: 'Icypeas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Email, and Data Enrichment.


  The Icypeas catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Icypeas'' developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, API reference, documentation, and 20 more developer resources.'
plans:
- name: Icypeas Plans Pricing
  plan_count: 8
  slug: icypeas-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 16
  name: Icypeas Rate Limits
  slug: icypeas-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Icypeas API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: icypeas-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 47.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 64.3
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
    score: 29.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Icypeas Authentication
  slug: icypeas-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Icypeas Domain Security
  slug: icypeas-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Icypeas Trust Center
  slug: icypeas-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: icypeas-com
tags:
- Company
- B2B
- Email
- Data Enrichment
website: https://www.icypeas.com
---
