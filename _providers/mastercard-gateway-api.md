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
    auth_clarity: bound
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Mastercard Gateway API Agentic Access
  operation_count: 14
  slug: mastercard-gateway-api-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- description: The Mastercard Payment Gateway API provides a comprehensive interface for integrating payments into applications, supporting multiple payment methods, currencies, and transaction types for merchants w
  name: Mastercard Gateway API
  slug: mastercard-gateway-api
- baseURL: https://ap-gateway.mastercard.com/api
  baseurl_source: declared
  description: The Merchant API from Mastercard Gateway API — 10 operation(s) for merchant.
  name: Mastercard Gateway API Merchant API
  slug: mastercard-gateway-api-merchant-api
artifact_total: 11
collections:
- collection_type: open
  name: Mastercard Payment Gateway REST Merchant API
  slug: open-mastercard-gateway-api-merchant-api
- collection_type: open
  name: Mastercard Payment Gateway REST API
  slug: open-mastercard-gateway-api
common:
- group: other
  href: https://artifacts.apis.io/mastercard-gateway-api/capabilities/mastercard-gateway-api-capability-edges.yml
  title: Mastercard Gateway API Business Capability Map
  type: CapabilityMap
  url: capabilities/mastercard-gateway-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mastercard-gateway-api/plans/mastercard-gateway-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mastercard-gateway-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mastercard-gateway-api/rate-limits/mastercard-gateway-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mastercard-gateway-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mastercard-gateway-api/finops/mastercard-gateway-api-finops.yml
  title: ''
  type: FinOps
  url: finops/mastercard-gateway-api-finops.yml
- group: company
  title: ''
  type: Website
  url: https://mastercard.com
- group: agent
  href: https://artifacts.apis.io/mastercard-gateway-api/agentic-access/mastercard-gateway-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mastercard-gateway-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mastercard-gateway-api/security/mastercard-gateway-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mastercard-gateway-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mastercard-gateway-api/authentication/mastercard-gateway-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mastercard-gateway-api-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mastercard-Gateway
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/mastercardgateway
- group: start
  title: ''
  type: Portal
  url: https://developer.mastercard.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.mastercard.com/account/sign-up
- group: start
  title: ''
  type: Login
  url: https://developer.mastercard.com/account/log-in
- group: operate
  title: ''
  type: Support
  url: https://developer.mastercard.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.mastercard.com/terms-of-use
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.mastercard.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/mastercard-gateway-api/terms/mastercard-gateway-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mastercard-gateway-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mastercard-gateway-api/eligibility/mastercard-gateway-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mastercard-gateway-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mastercard-gateway-api/ai-preferences/mastercard-gateway-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mastercard-gateway-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mastercard-gateway-api/data-license/mastercard-gateway-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mastercard-gateway-api-data-license.yml
created: '2024-11-28'
description: The Mastercard Payment Gateway provides a robust, developer-friendly REST API for integrating payment processing into applications. It supports a wide range of payment methods, currencies, and transaction types for merchants and payment service providers.
finops:
- has_sources: false
  method: generated
  name: Mastercard Gateway API Finops
  primary_unit: request
  service_category: API
  slug: mastercard-gateway-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mastercard-gateway-api.png
layout: provider
modified: '2026-09-16'
name: Mastercard Gateway API
nav: Providers
network: true
overview: 'Mastercard Gateway API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Merchant API, and 1 more. Tagged areas include Credit Cards, Gateways, Payment Processing, and Payments.


  The Mastercard Gateway API catalog on APIs.io includes 1 Spectral governance ruleset.


  Mastercard Gateway API''s developer surface includes authentication, developer portal, signup flow, support, and 16 more developer resources.'
plans:
- name: Mastercard Gateway API Plans Pricing
  plan_count: 3
  slug: mastercard-gateway-api-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Mastercard Gateway API Rate Limits
  slug: mastercard-gateway-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Mastercard Gateway API API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: mastercard-gateway-api-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 19.5
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 38.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.14
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mastercard-gateway-api/mastercard-gateway-api-2026-06-20T185023.png
security:
- kind: authentication
  name: Mastercard Gateway API Authentication
  slug: mastercard-gateway-api-authentication
  summary_line: http/mutualTLS · 2 schemes
- kind: domain-security
  name: Mastercard Gateway API Domain Security
  slug: mastercard-gateway-api-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mastercard-gateway-api
tags:
- Credit Cards
- Gateways
- Payment Processing
- Payments
website: https://mastercard.com
---
