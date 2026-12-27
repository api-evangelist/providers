---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides BookingAutomation integration allowing automated syncing of booking data via ChargeAutomation's API.
  name: BookingAutomation API
  slug: bookingautomation-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/chargeautomation/rate-limits/chargeautomation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chargeautomation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chargeautomation/plans/chargeautomation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chargeautomation-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/chargeautomation/authentication/chargeautomation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chargeautomation-authentication.yml
- group: design
  href: https://artifacts.apis.io/chargeautomation/errors/chargeautomation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chargeautomation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chargeautomation/conformance/chargeautomation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chargeautomation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chargeautomation/llms/chargeautomation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chargeautomation-llms.txt
- group: auth
  href: https://artifacts.apis.io/chargeautomation/well-known/chargeautomation-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chargeautomation-help-security.txt
- group: agent
  href: https://artifacts.apis.io/chargeautomation/well-known/chargeautomation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chargeautomation-well-known.yml
- group: other
  href: https://artifacts.apis.io/chargeautomation/hosts/chargeautomation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chargeautomation-hosts.yml
- group: other
  href: https://artifacts.apis.io/chargeautomation/vendors/chargeautomation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chargeautomation-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chargeautomation.com/terms-of-service/
- group: operate
  href: https://help.chargeautomation.com/en/
  title: ''
  type: Support
  url: https://help.chargeautomation.com/en/?_gl=1*1q587zh*_gcl_au*MTM0ODI1Njk4NC4xNzQ0Mjg5MTE4
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chargeautomation.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://chargeautomation.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.chargeautomation.com/login
- group: company
  title: ''
  type: Blog
  url: https://chargeautomation.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: http://help.chargeautomation.com/en/articles/10331994-sales-onboarding-support-links
- group: docs
  title: ''
  type: Documentation
  url: https://help.chargeautomation.com/
- group: auth
  href: https://artifacts.apis.io/chargeautomation/security/chargeautomation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chargeautomation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chargeautomation.com/
- group: commercial
  href: https://artifacts.apis.io/chargeautomation/terms/chargeautomation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chargeautomation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chargeautomation/privacy/chargeautomation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chargeautomation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chargeautomation/eligibility/chargeautomation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chargeautomation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chargeautomation/ai-preferences/chargeautomation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chargeautomation-ai-preferences.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation provides integration guides but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://help.chargeautomation.com/en/articles/14156479-bookingautomation-api-chargeautomation-integration.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: ChargeAutomation provides guest experience software for hotels, vacation rentals, and property managers, enabling online check‑in, secure payments, deposits, upsells, and guest access management from a single platform. The solution automates the entire stay lifecycle, streamlining operations for hospitality businesses while enhancing guest satisfaction through seamless digital interactions. With integrations to major property management systems, ChargeAutomation helps operators reduce manual work, improve revenue, and deliver a modern, contact‑less experience.
image: https://chargeautomation.com/wp-content/uploads/2026/10/og-homepage-1200x630-1.png
layout: provider
modified: '2026-10-28'
name: ChargeAutomation
nav: Providers
network: true
overview: 'ChargeAutomation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Guest Experience, Payments, and Property Management.


  ChargeAutomation''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: ChargeAutomation Plans Pricing
  plan_count: 4
  slug: chargeautomation-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: ChargeAutomation Rate Limits
  slug: chargeautomation-rate-limits
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chargeautomation/chargeautomation-2026-11-03T123849.png
security:
- kind: authentication
  name: ChargeAutomation Authentication
  slug: chargeautomation-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ChargeAutomation Domain Security
  slug: chargeautomation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chargeautomation
tags:
- Company
- Hospitality
- Guest Experience
- Payments
- Property Management
website: https://chargeautomation.com/
---
