---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Fonoa Agentic Access
  operation_count: 10
  slug: fonoa-agentic-access
  summary_line: 10 operations · 8 acting
api_count: 4
apis:
- description: Webhooks management API for configuring real-time event notifications from Fonoa's platform. Recommended over polling for transaction status updates and e-invoicing compliance events.
  name: Fonoa Webhooks API
  slug: webhooks-api
- baseURL: https://api.fonoa.com/validate
  baseurl_source: declared
  description: The Lookup V2 API from Fonoa — 5 operation(s) for lookup v2.
  name: Fonoa Lookup V2 API
  slug: fonoa-lookup-v2-api
- baseURL: https://api.fonoa.com/validate
  baseurl_source: declared
  description: The Onboarding API from Fonoa — 1 operation(s) for onboarding.
  name: Fonoa Onboarding API
  slug: fonoa-onboarding-api
- baseURL: https://api.fonoa.com/validate
  baseurl_source: declared
  description: The Tax API from Fonoa — 1 operation(s) for tax.
  name: Fonoa Tax API
  slug: fonoa-tax-api
- baseURL: https://api.fonoa.com/validate
  baseurl_source: declared
  description: The Transactions API from Fonoa — 1 operation(s) for transactions.
  name: Fonoa Transactions API
  slug: fonoa-transactions-api
artifact_total: 19
collections:
- collection_type: open
  name: Fonoa E-Invoicing Lookup V2 API
  slug: open-fonoa-lookup-v2-api
- collection_type: open
  name: Fonoa E-Invoicing Lookup V2 Onboarding API
  slug: open-fonoa-onboarding-api
- collection_type: open
  name: Fonoa E-Invoicing Lookup V2 Tax API
  slug: open-fonoa-tax-api
- collection_type: open
  name: Fonoa E-Invoicing Lookup V2 Transactions API
  slug: open-fonoa-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/fonoa/capabilities/fonoa-capability-edges.yml
  title: Fonoa Business Capability Map
  type: CapabilityMap
  url: capabilities/fonoa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fonoa/agentic-access/fonoa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fonoa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fonoa/security/fonoa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fonoa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fonoa/security/fonoa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fonoa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fonoa/security/fonoa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fonoa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fonoa/authentication/fonoa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fonoa-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fonoa.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fonoa.com/reference/welcome-to-fonoa
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fonoa.com/reference/getting-started-with-fonoa-api
- group: auth
  title: ''
  type: Authentication
  url: https://docs.fonoa.com/reference/api-authentication-overview
- group: other
  title: ''
  type: Environments
  url: https://docs.fonoa.com/reference/environments
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.fonoa.com/reference/change-log
- group: company
  title: ''
  type: Blog
  url: https://www.fonoa.com/resources/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fonoa
- group: other
  title: ''
  type: X
  url: https://twitter.com/Fonoa_HQ
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fonoa-Tech
- group: auth
  title: ''
  type: Security
  url: https://www.fonoa.com/resources/security
- group: commercial
  href: https://artifacts.apis.io/fonoa/plans/fonoa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fonoa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fonoa/rate-limits/fonoa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fonoa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fonoa/finops/fonoa-finops.yml
  title: ''
  type: FinOps
  url: finops/fonoa-finops.yml
- group: design
  href: https://artifacts.apis.io/fonoa/json-ld/fonoa-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/fonoa-context.jsonld
- group: other
  href: https://artifacts.apis.io/fonoa/compliance/fonoa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fonoa-compliance.yml
created: '2026-06-12'
description: Fonoa is a global indirect tax automation platform that connects the full indirect tax lifecycle on one platform, serving enterprises across 100+ countries and jurisdictions. The platform provides APIs for real-time tax ID validation across 120+ countries, VAT/GST and sales tax calculation, e-invoicing compliance with local mandates, transaction reporting, and automated multi-country tax return filing. Companies such as Zoom, Uber, Booking.com, and Remote.com rely on Fonoa to automate and manage their global indirect tax obligations through a single API integration.
finops:
- has_sources: false
  method: generated
  name: Fonoa Finops
  primary_unit: ''
  service_category: ''
  slug: fonoa-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fonoa.png
jsonld:
- class_count: 46
  name: Fonoa Context
  property_count: 2
  slug: fonoa-context
layout: provider
modified: '2026-06-12'
name: Fonoa
nav: Providers
network: true
overview: 'Fonoa publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Lookup V2 API, Onboarding API, Tax API, and 2 more. Tagged areas include Tax, VAT, GST, E-Invoicing, and Tax Automation.


  The Fonoa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fonoa''s developer surface includes authentication, documentation, getting-started guide, changelog, engineering blog, and 17 more developer resources.'
plans:
- name: Fonoa Plans Pricing
  plan_count: 1
  slug: fonoa-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Fonoa Rate Limits
  slug: fonoa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Fonoa API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 2
  slug: fonoa-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.28
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 63.2
    developer_ergonomics: 34.9
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fonoa/fonoa-2026-06-20T181458.png
security:
- kind: authentication
  name: Fonoa Authentication
  slug: fonoa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fonoa Domain Security
  slug: fonoa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fonoa Vulnerability Disclosure
  slug: fonoa-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Fonoa Trust Center
  slug: fonoa-trust-center
  summary_line: GDPR
slug: fonoa
tags:
- Tax
- VAT
- GST
- E-Invoicing
- Tax Automation
- Tax Compliance
- Tax Calculation
- Tax ID Validation
- Invoice Generation
- Global Tax
- Indirect Tax
- Fintech
website: https://www.fonoa.com
---
