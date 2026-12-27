---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/novidea/security/novidea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novidea-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://novidea.com
- group: company
  title: Blog
  type: Blog
  url: https://novidea.com/blog/
- group: operate
  title: Customer Support Portal
  type: Support
  url: https://novidea-crm.my.site.com/support/login
- group: commercial
  title: Pricing
  type: Pricing
  url: https://novidea.com/pricing/
- group: commercial
  title: Subscription Agreement
  type: TermsOfService
  url: https://novidea.com/subscription-agreement/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://novidea.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/novidea/terms/novidea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/novidea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/novidea/privacy/novidea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/novidea-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/novidea/eligibility/novidea-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/novidea-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/novidea/ai-preferences/novidea-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/novidea-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/novidea/data-license/novidea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/novidea-data-license.yml
created: '2026-07-17'
description: Novidea is a cloud-native insurance management platform built on Salesforce that helps insurance brokers, MGAs (managing general agents), coverholders, and carriers digitize the full insurance distribution lifecycle across front, middle, and back office operations. The platform unifies quoting, underwriting, binding, policy administration, claims, and accounting with real-time data and analytics, workflow automation, document generation, and customer portals. It markets a "truly open API framework" and an "API a la carte" offering for extending and integrating the platform, but does not publish a public developer portal, API reference, OpenAPI definition, or SDKs; its API surface is delivered to customers on top of the Salesforce platform. Novidea is backed by Battery Ventures and serves insurance distribution businesses globally.
image: https://novidea.com/wp-content/uploads/2023/08/optimized.jpg
layout: provider
modified: '2026-07-20'
name: Novidea
nav: Providers
network: true
overview: 'Novidea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Insurance Distribution, and Insurance Software.


  Novidea''s developer surface includes engineering blog, support, pricing, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/novidea/novidea-2026-08-07T185618.png
security:
- kind: domain-security
  name: Novidea Domain Security
  slug: novidea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novidea
tags:
- Company
- Insurance
- Insurtech
- Insurance Distribution
- Insurance Software
- Brokerage
- MGA
- Salesforce
- Claims
- Underwriting
website: https://novidea.com
---
