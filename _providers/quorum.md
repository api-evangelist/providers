---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Quorum Software Agentic Access
  operation_count: 9
  slug: quorum-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- description: Quorum Royalty Accounting API enables access to royalty payment calculations, owner statements, suspense management, and title data for oil and gas mineral rights owners and operators.
  name: Quorum Royalty Accounting API
  slug: quorum-royalty-accounting-api
- description: Quorum Production Reporting API provides access to well production volumes, allocations, gas balancing, and regulatory reporting data for upstream oil and gas operations.
  name: Quorum Production Reporting API
  slug: quorum-production-reporting-api
- baseURL: https://api.quorumsoftware.com/v1
  baseurl_source: declared
  description: Oil and gas lease management
  name: Quorum Software Leases API
  slug: quorum-leases-api
- baseURL: https://api.quorumsoftware.com/v1
  baseurl_source: declared
  description: Mineral interest owner management
  name: Quorum Software Owners API
  slug: quorum-owners-api
- baseURL: https://api.quorumsoftware.com/v1
  baseurl_source: declared
  description: Land tract records
  name: Quorum Software Tracts API
  slug: quorum-tracts-api
- baseURL: https://api.quorumsoftware.com/v1
  baseurl_source: declared
  description: Well master data
  name: Quorum Software Wells API
  slug: quorum-wells-api
- baseURL: https://api.quorumsoftware.com/v1
  baseurl_source: declared
  description: Division order management
  name: Quorum Software Division Orders API
  slug: quorum-division-orders-api
artifact_total: 24
collections:
- collection_type: open
  name: Quorum Land Management DivisionOrders API
  slug: open-quorum-divisionorders-api
- collection_type: open
  name: Quorum Land Management API
  slug: open-quorum-land-management
- collection_type: open
  name: Quorum Land Management DivisionOrders Leases API
  slug: open-quorum-leases-api
- collection_type: open
  name: Quorum Land Management DivisionOrders Owners API
  slug: open-quorum-owners-api
- collection_type: open
  name: Quorum Land Management DivisionOrders Tracts API
  slug: open-quorum-tracts-api
- collection_type: open
  name: Quorum Land Management DivisionOrders Wells API
  slug: open-quorum-wells-api
common:
- group: commercial
  href: https://artifacts.apis.io/quorum/plans/quorum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quorum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quorum/rate-limits/quorum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quorum-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quorum/finops/quorum-finops.yml
  title: ''
  type: FinOps
  url: finops/quorum-finops.yml
- group: agent
  href: https://artifacts.apis.io/quorum/agentic-access/quorum-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quorum-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quorum/security/quorum-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quorum-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quorum/security/quorum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quorum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quorum/authentication/quorum-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quorum-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quorum/scopes/quorum-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quorum-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QuorumUS
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quorum-software
- group: start
  title: ''
  type: Portal
  url: https://www.quorumsoftware.com/
- group: company
  title: ''
  type: Website
  url: https://www.quorumsoftware.com/
- group: operate
  title: ''
  type: Support
  url: https://community.quorumsoftware.com/s/login/
- group: company
  title: ''
  type: Blog
  url: https://resources.quorumsoftware.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quorumsoftware.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quorumsoftware.com/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/quorum/terms/quorum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quorum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quorum/privacy/quorum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quorum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quorum/eligibility/quorum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quorum-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quorum/ai-preferences/quorum-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quorum-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quorum/data-license/quorum-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quorum-data-license.yml
created: '2026-03-18'
description: Quorum Software is a leading provider of energy software for upstream oil and gas operations, providing solutions for land management, royalty accounting, production reporting, and operational data management.
finops:
- has_sources: true
  method: generated
  name: Quorum Software Finops
  primary_unit: ''
  service_category: Energy Software
  slug: quorum-finops
  template: false
image: https://www.quorumsoftware.com/hubfs/quorum-logo.svg
json_schemas:
- name: Quorum Oil & Gas Lease
  property_count: 19
  slug: quorum-lease
jsonld:
- class_count: 0
  name: Quorum Context
  property_count: 35
  slug: quorum-context
layout: provider
modified: '2026-05-19'
name: Quorum Software
nav: Providers
network: true
overview: 'Quorum Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Leases API, Owners API, Tracts API, and 4 more. Tagged areas include Energy, Oil and Gas, Upstream, Land Management, and Royalty Accounting.


  The Quorum Software catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quorum Software''s developer surface includes authentication, developer portal, support, engineering blog, and 17 more developer resources.'
plans:
- name: Quorum Software Plans Pricing
  plan_count: 1
  slug: quorum-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Quorum Software Rate Limits
  slug: quorum-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Quorum Software — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: quorum-jsonschema-spectral-rules
scopes:
- name: Quorum Software Scopes
  scope_count: 2
  slug: quorum-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 13.2
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.7
    catalog_earned_first_party: 0.0
    catalog_gap: 62.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 9.8
    contract_quality: 63.4
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quorum/quorum-2026-06-20T192444.png
security:
- kind: authentication
  name: Quorum Software Authentication
  slug: quorum-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Quorum Software Domain Security
  slug: quorum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Quorum Software Trust Center
  slug: quorum-trust-center
  summary_line: SOC 2, ISO 27001
slug: quorum
tags:
- Energy
- Oil and Gas
- Upstream
- Land Management
- Royalty Accounting
- Production Reporting
website: https://www.quorumsoftware.com/
---
