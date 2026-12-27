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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mantle/plans/mantle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mantle-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.withmantle.com/feed/
- group: company
  title: ''
  type: Website
  url: https://withmantle.com/
- group: docs
  title: ''
  type: Documentation
  url: https://withmantle.com/help
- group: company
  title: ''
  type: Blog
  url: https://blog.withmantle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://withmantle.com/equity/pricing
- group: operate
  title: ''
  type: Support
  url: https://withmantle.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withmantle.com/resources/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withmantle.com/resources/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://withmantle.com/security
- group: design
  href: https://artifacts.apis.io/mantle/conformance/mantle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mantle-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mantle/security/mantle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mantle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mantle/terms/mantle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mantle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mantle/privacy/mantle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mantle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mantle/compliance/mantle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mantle-compliance.yml
- group: other
  href: https://artifacts.apis.io/mantle/eligibility/mantle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mantle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mantle/ai-preferences/mantle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mantle-ai-preferences.yml
created: '2026-07-17'
description: 'Mantle is an AI-powered data platform for alternative assets management, positioning itself as "alternative assets data, structured for the agentic era." It offers two products: Mantle Equity, a cap table management platform for founders and CFOs covering fundraising, SAFEs, stock options, 409A valuations, and QSBS attestation; and Mantle Portal, a portfolio management and insights product for institutional investors such as endowments and family offices. Mantle converts fragmented documents into structured, trustworthy data and layers AI workflows on top. The company is SOC 2 Type II compliant and is backed by Sierra Ventures. As of this enrichment pass no public developer API or API documentation was found; the product is delivered as a hosted SaaS application with an end-user help center.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mantle.png
layout: provider
modified: '2026-10-06'
name: Mantle
nav: Providers
network: true
overview: 'Mantle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cap Table, Equity Management, and Portfolio Management.


  Mantle''s developer surface includes documentation, engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: Mantle Plans Pricing
  plan_count: 4
  slug: mantle-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 25.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 26.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mantle/mantle-2026-07-25T230108.png
security:
- kind: domain-security
  name: Mantle Domain Security
  slug: mantle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mantle
tags:
- Company
- Artificial Intelligence
- Cap Table
- Equity Management
- Portfolio Management
- Alternative Assets
- Fintech
- Software-as-a-Service
- 409A Valuation
website: https://withmantle.com/
---
