---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Spendflo API provides programmatic access to SaaS spend management, procurement workflows, vendor management, usage analytics, and contract management data. It enables enterprise-grade integration
  name: Spendflo API
  slug: spendflo-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/spendflo/plans/spendflo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spendflo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spendflo/rate-limits/spendflo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spendflo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spendflo/finops/spendflo-finops.yml
  title: ''
  type: FinOps
  url: finops/spendflo-finops.yml
- group: auth
  href: https://artifacts.apis.io/spendflo/security/spendflo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spendflo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spendflo/security/spendflo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spendflo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spendflo/security/spendflo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spendflo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spendflo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.spendflo.com/blog
- group: company
  title: ''
  type: About
  url: https://www.spendflo.com/what-is-spendflo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spendflo.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://www.spendflo.com/integrations
- group: other
  title: ''
  type: Vendors
  url: https://www.spendflo.com/vendors
- group: other
  title: ''
  type: UsageAnalytics
  url: https://www.spendflo.com/usage-analytics
- group: other
  title: ''
  type: VendorManagement
  url: https://www.spendflo.com/vendor-management
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.spendflo.com/support/home
- group: start
  title: ''
  type: Login
  url: https://app.spendflo.com/
- group: start
  title: ''
  type: Signup
  url: https://www.spendflo.com/book-a-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spendflo
- group: other
  href: https://artifacts.apis.io/spendflo/compliance/spendflo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spendflo-compliance.yml
created: '2026-03-16'
description: Spendflo is an AI-native procurement platform that centralizes intake-to-pay, enforces procurement policy, and reduces SaaS and vendor spend by combining AI-powered automation with expert-led negotiation. The Flash AI suite includes a Contract Analyst, Payables Agent, Procurement Analyst, and AI Workflow Builder. The platform provides intake management, supplier management, PO management, contract management, usage analytics, conversational reporting, and pricing benchmarks, with native integrations to finance (NetSuite, QuickBooks, Coupa, Xero), SSO (Okta, Azure AD), HRMS (BambooHR, HiBob), procurement (Jira, Ironclad, DocuSign, Slack), and spend tools.
examples:
- key_count: 17
  name: Spendflo Vendor Example
  slug: spendflo-vendor-example
finops:
- has_sources: false
  method: generated
  name: Spendflo Finops
  primary_unit: request
  service_category: API
  slug: spendflo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spendflo.png
json_schemas:
- name: Spendflo Vendor
  property_count: 17
  slug: spendflo-vendor
json_structures:
- name: Spendflo Vendor Structure
  property_count: 0
  slug: spendflo-vendor-structure
jsonld:
- class_count: 10
  name: Spendflo Context
  property_count: 13
  slug: spendflo-context
layout: provider
modified: '2026-05-02'
name: Spendflo
nav: Providers
network: true
overview: 'Spendflo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include License Management, Procurement, SaaS Management, Spend Management, and Usage Analytics.


  The Spendflo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spendflo''s developer surface includes engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Spendflo Plans Pricing
  plan_count: 3
  slug: spendflo-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Spendflo Rate Limits
  slug: spendflo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spendflo — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spendflo-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Spendflo API Rules
  rule_count: 4
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 2
  slug: spendflo-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 29.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 26.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 30.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spendflo/spendflo-2026-06-20T194314.png
security:
- kind: domain-security
  name: Spendflo Domain Security
  slug: spendflo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spendflo Vulnerability Disclosure
  slug: spendflo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Spendflo Trust Center
  slug: spendflo-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: spendflo
tags:
- License Management
- Procurement
- SaaS Management
- Spend Management
- Usage Analytics
- Vendor Management
website: https://www.spendflo.com/
---
