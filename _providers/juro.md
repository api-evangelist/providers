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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Juro Agentic Access
  operation_count: 16
  slug: juro-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.juro.com/v3
  baseurl_source: declared
  description: Create, read, update, delete, and upload contracts.
  name: Juro Contracts API
  slug: juro-contracts-api
- baseURL: https://api.juro.com/v3
  baseurl_source: declared
  description: API status and key validity.
  name: Juro Health API
  slug: juro-health-api
- baseURL: https://api.juro.com/v3
  baseurl_source: declared
  description: Send contracts for e-signature and apply signatures.
  name: Juro Signatures API
  slug: juro-signatures-api
- baseURL: https://api.juro.com/v3
  baseurl_source: declared
  description: List and retrieve contract templates.
  name: Juro Templates API
  slug: juro-templates-api
- baseURL: https://api.juro.com/v3
  baseurl_source: declared
  description: Subscribe to contract lifecycle events (modeled).
  name: Juro Webhooks API
  slug: juro-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: Juro Contracts API
  slug: open-juro-contracts-api
- collection_type: open
  name: Juro Contracts Health API
  slug: open-juro-health-api
- collection_type: open
  name: Juro Contracts Signatures API
  slug: open-juro-signatures-api
- collection_type: open
  name: Juro Contracts Templates API
  slug: open-juro-templates-api
- collection_type: open
  name: Juro Contracts Webhooks API
  slug: open-juro-webhooks-api
- collection_type: open
  name: Juro API
  slug: open-juro
common:
- group: auth
  href: https://artifacts.apis.io/juro/security/juro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juro-domain-security.yml
- group: other
  href: https://artifacts.apis.io/juro/capabilities/juro-capability-edges.yml
  title: Juro Business Capability Map
  type: CapabilityMap
  url: capabilities/juro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/juro/agentic-access/juro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/juro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/juro/authentication/juro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juro-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juro
- group: company
  title: ''
  type: Website
  url: https://juro.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.juro.com/
- group: commercial
  href: https://artifacts.apis.io/juro/plans/juro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/juro/rate-limits/juro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/juro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/juro/finops/juro-finops.yml
  title: ''
  type: FinOps
  url: finops/juro-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://juro.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juro.com/terms/api-terms
- group: company
  title: ''
  type: Blog
  url: https://juro.com/learn
- group: commercial
  href: https://artifacts.apis.io/juro/terms/juro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/juro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/juro/eligibility/juro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/juro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/juro/data-license/juro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/juro-data-license.yml
created: '2026-07-11'
description: Juro is an AI-native contract automation and contract lifecycle management (CLM) platform where legal, sales, HR, and finance teams create, negotiate, sign, and manage contracts in one browser-based workspace. Juro exposes a documented public REST API (v3, base https://api.juro.com/v3, with a sandbox at https://api-sandbox.juro.io/v3) authenticated with an x-api-key header. The API lets external systems initiate contracts from templates, upload PDFs, edit smart fields, send contracts for e-signature, download signed PDFs, and subscribe to a dozen-plus contract lifecycle webhook events (contract.created, contract.signed, approval events, and more). API access is plan-gated - it is included with a Juro subscription and enabled through your Customer Success Manager - so live calls require an eligible plan and issued key.
finops:
- has_sources: true
  method: generated
  name: Juro Finops
  primary_unit: ''
  service_category: Contract Lifecycle Management
  slug: juro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/juro.png
layout: provider
modified: '2026-07-11'
name: Juro
nav: Providers
network: true
overview: 'Juro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Contracts API, Health API, Signatures API, and 2 more. Tagged areas include Contract Management, Contract Lifecycle Management, Contract Automation, Legal, and Legal Tech.


  The Juro catalog on APIs.io includes 1 Spectral governance ruleset.


  Juro''s developer surface includes authentication, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Juro Plans Pricing
  plan_count: 3
  slug: juro-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Juro Rate Limits
  slug: juro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Juro API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: juro-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 58.4
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/juro/juro-2026-07-25T223336.png
security:
- kind: authentication
  name: Juro Authentication
  slug: juro-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Juro Domain Security
  slug: juro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: juro
tags:
- Contract Management
- Contract Lifecycle Management
- Contract Automation
- Legal
- Legal Tech
- E-Signature
- Contracts
website: https://juro.com
---
