---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CCH Tagetik Agentic Access
  operation_count: 2
  slug: tagetik-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: 'SCIM v2 (System for Cross-domain Identity Management) API for automated user provisioning and deprovisioning in CCH Tagetik. Supports synchronizing users and groups from Microsoft Entra ID (Azure AD) '
  name: CCH Tagetik SCIM API
  slug: cch-tagetik-scim-api
- baseURL: https://{your-tagetik-environment}/
  baseurl_source: declared
  description: The Financial Data API from CCH Tagetik — 1 operation(s) for financial data.
  name: CCH Tagetik Financial Data API
  slug: tagetik-financial-data-api
- baseURL: https://{your-tagetik-environment}/
  baseurl_source: declared
  description: The Metadata API from CCH Tagetik — 1 operation(s) for metadata.
  name: CCH Tagetik Metadata API
  slug: tagetik-metadata-api
artifact_total: 19
collections:
- collection_type: open
  name: CCH Tagetik OData API
  slug: open-cch-tagetik-odata
- collection_type: open
  name: CCH Tagetik OData Financial Data API
  slug: open-tagetik-financial-data-api
- collection_type: open
  name: CCH Tagetik OData Financial Data Metadata API
  slug: open-tagetik-metadata-api
common:
- group: commercial
  href: https://artifacts.apis.io/tagetik/plans/tagetik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tagetik-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tagetik/rate-limits/tagetik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tagetik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tagetik/finops/tagetik-finops.yml
  title: ''
  type: FinOps
  url: finops/tagetik-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.wolterskluwer.com/en/news
- group: agent
  href: https://artifacts.apis.io/tagetik/agentic-access/tagetik-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tagetik-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tagetik/security/tagetik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagetik-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tagetik/authentication/tagetik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tagetik-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tagetik/scopes/tagetik-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tagetik-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tagetik
- group: company
  title: ''
  type: Website
  url: https://www.wolterskluwer.com/en/solutions/cch-tagetik
- group: docs
  title: ''
  type: Documentation
  url: https://help.tagetik.com
- group: build
  title: ''
  type: Technology Integrations
  url: https://www.wolterskluwer.com/en/solutions/cch-tagetik/technology-integrations
- group: operate
  title: ''
  type: Support
  url: https://www.wolterskluwer.com/en/solutions/cch-tagetik/services/support
- group: build
  title: ''
  type: Power BI Integration
  url: https://learn.microsoft.com/en-us/power-query/connectors/wolters-kluwer-cch-tagetik
- group: learn
  title: ''
  type: Azure AD SSO Tutorial
  url: https://learn.microsoft.com/azure/active-directory/saas-apps/cch-tagetik-tutorial
- group: learn
  title: ''
  type: Training
  url: https://www.academy.registration.tagetik.com
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/tagetik/refs/heads/main/json-schema/cch-tagetik-financial-record-schema.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/tagetik/refs/heads/main/vocabulary/tagetik-vocabulary.yml
created: '2025-01-15'
description: CCH Tagetik (a Wolters Kluwer solution) is a comprehensive Corporate Performance Management platform covering financial close and consolidation, extended planning and analysis, ESG and regulatory reporting, and corporate tax management. The platform exposes data via OData v4 REST APIs and SCIM, enabling integration with Power BI, Qlik, SAP HANA, and other BI tools. OAuth 2.0 and Basic Authentication are supported for secure access.
examples:
- key_count: 2
  name: Cch Tagetik Query Financial Data Example
  slug: cch-tagetik-query-financial-data-example
finops:
- has_sources: false
  method: generated
  name: CCH Tagetik Finops
  primary_unit: request
  service_category: API
  slug: tagetik-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tagetik.png
json_schemas:
- name: Financial Record
  property_count: 18
  slug: cch-tagetik-financial-record
json_structures:
- name: Cch Tagetik Financial Record Structure
  property_count: 0
  slug: cch-tagetik-financial-record-structure
jsonld:
- class_count: 3
  name: Tagetik Context
  property_count: 20
  slug: tagetik-context
layout: provider
modified: '2026-10-06'
name: CCH Tagetik
nav: Providers
network: true
overview: 'CCH Tagetik publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Financial Data API, Metadata API, and 1 more. Tagged areas include Analytics, Budgeting, Corporate Performance Management, ESG, and Financial Close.


  The CCH Tagetik catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CCH Tagetik''s developer surface includes engineering blog, authentication, documentation, support, training material, and 13 more developer resources.'
plans:
- name: CCH Tagetik Plans Pricing
  plan_count: 3
  slug: tagetik-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: CCH Tagetik Rate Limits
  slug: tagetik-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: CCH Tagetik — cch tagetik odata rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 4
  slug: cch-tagetik-odata-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CCH Tagetik — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tagetik-jsonschema-spectral-rules
scopes:
- name: CCH Tagetik Scopes
  scope_count: 1
  slug: tagetik-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 60.2
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tagetik/tagetik-2026-06-20T194856.png
security:
- kind: authentication
  name: CCH Tagetik Authentication
  slug: tagetik-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CCH Tagetik Domain Security
  slug: tagetik-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tagetik
tags:
- Analytics
- Budgeting
- Corporate Performance Management
- ESG
- Financial Close
- Financial Consolidation
- Financial Planning
- OData
- Reporting
website: https://www.wolterskluwer.com/en/solutions/cch-tagetik
---
