---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GoodHire Agentic Access
  operation_count: 8
  slug: goodhire-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.goodhire.com
  baseurl_source: declared
  description: List available screening packages (product bundles) and prices.
  name: GoodHire Packages API
  slug: goodhire-packages-api
- baseURL: https://api.goodhire.com
  baseurl_source: declared
  description: Partner API app-access flow for embedded HR platforms.
  name: GoodHire Partner API
  slug: goodhire-partner-api
- baseURL: https://api.goodhire.com
  baseurl_source: declared
  description: Order and track background check reports.
  name: GoodHire Reports API
  slug: goodhire-reports-api
- baseURL: https://api.goodhire.com
  baseurl_source: declared
  description: Manage the users who order and are associated with reports.
  name: GoodHire Requestors API
  slug: goodhire-requestors-api
- baseURL: https://api.goodhire.com
  baseurl_source: declared
  description: The GoodHire API API from GoodHire — 0 operation(s) for goodhire api.
  name: GoodHire API
  slug: goodhire-goodhire-api-api
artifact_total: 16
collections:
- collection_type: open
  name: GoodHire Packages API
  slug: open-goodhire-packages-api
- collection_type: open
  name: GoodHire Packages Partner API
  slug: open-goodhire-partner-api
- collection_type: open
  name: GoodHire Packages Reports API
  slug: open-goodhire-reports-api
- collection_type: open
  name: GoodHire Packages Requestors API
  slug: open-goodhire-requestors-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.goodhire.com/blog/
- group: other
  href: https://artifacts.apis.io/goodhire/capabilities/goodhire-capability-edges.yml
  title: GoodHire Business Capability Map
  type: CapabilityMap
  url: capabilities/goodhire-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/goodhire/agentic-access/goodhire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goodhire-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/goodhire/security/goodhire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodhire-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/goodhire/authentication/goodhire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodhire-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goodhire
- group: company
  title: ''
  type: Website
  url: https://www.goodhire.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.goodhire.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goodhire.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/goodhire/plans/goodhire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodhire-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/goodhire/rate-limits/goodhire-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goodhire-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goodhire/finops/goodhire-finops.yml
  title: ''
  type: FinOps
  url: finops/goodhire-finops.yml
created: '2026-07-03'
description: GoodHire is an FCRA-compliant employment background check platform aimed at small and midsize businesses, offering criminal, identity, employment, education, and reference screening with candidate self-consent workflows. GoodHire was acquired by Checkr (the developer-first background check company) in 2021 - the deal was reported at roughly $400M - and now operates as "GoodHire, A Checkr Company." The GoodHire API is a RESTful, FCRA-compliant background screening API split into a Customer API (a single company ordering its own reports) and a Partner API (HR platforms that let their employer customers order GoodHire reports). Background checks are ordered by creating a report object tied to a candidate and a package; status changes are delivered via webhooks. API keys are gated - developers request access from api@goodhire.com and build against a sandbox before production.
finops:
- has_sources: true
  method: generated
  name: GoodHire Finops
  primary_unit: ''
  service_category: Background Screening and Compliance
  slug: goodhire-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goodhire.png
layout: provider
modified: '2026-10-06'
name: GoodHire
nav: Providers
network: true
overview: 'GoodHire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Packages API, Partner API, Reports API, and 2 more. Tagged areas include Background Checks, Employment Screening, Identity Verification, Human Resources, and Compliance.


  The GoodHire catalog on APIs.io includes 1 Spectral governance ruleset.


  GoodHire''s developer surface includes engineering blog, authentication, documentation, pricing, and 8 more developer resources.'
plans:
- name: GoodHire Plans Pricing
  plan_count: 4
  slug: goodhire-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: GoodHire Rate Limits
  slug: goodhire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: GoodHire API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 1
  slug: goodhire-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.8
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 54.3
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/goodhire/goodhire-2026-07-25T220045.png
security:
- kind: authentication
  name: GoodHire Authentication
  slug: goodhire-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GoodHire Domain Security
  slug: goodhire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodhire
tags:
- Background Checks
- Employment Screening
- Identity Verification
- Human Resources
- Compliance
- FCRA
- Checkr
website: https://www.goodhire.com/
---
