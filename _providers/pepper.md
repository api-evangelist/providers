---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pepper/plans/pepper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pepper-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.usepepper.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usepepper.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.usepepper.com/resources
- group: start
  title: ''
  type: Login
  url: https://distributors.usepepper.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.usepepper.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usepepper.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usepepper.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.usepepper.com/solutions/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.usepepper.com/solutions/security
- group: design
  href: https://artifacts.apis.io/pepper/conformance/pepper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pepper-conformance.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.usepepper.com/
- group: auth
  href: https://artifacts.apis.io/pepper/security/pepper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepper-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pepper/llms/pepper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pepper-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pepper/terms/pepper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pepper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pepper/privacy/pepper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pepper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pepper/compliance/pepper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pepper-compliance.yml
- group: other
  href: https://artifacts.apis.io/pepper/eligibility/pepper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pepper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pepper/ai-preferences/pepper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pepper-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pepper/data-license/pepper-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pepper-data-license.yml
created: '2026-07-17'
description: Pepper is an AI-first operating platform for independent food and beverage distributors, helping them compete with larger enterprises through automation and digital tooling. Its product suite spans a B2C-style Storefront for operator ordering, an AI Order Agent that captures orders across voice, text, image, and handwriting, a Sales Hub for reps, a Marketing Hub for direct-to-operator advertising, and a Finance Hub for payments and collections. Pepper integrates with 70+ ERP systems and serves broadline, produce, seafood, meat, JanSan, convenience, coffee, alcohol, and ice cream distribution. The company is backed by Greylock, ICONIQ Capital, and Index Ventures. Pepper does not currently publish a public API or developer portal; this profile captures its public company and security surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pepper.png
layout: provider
modified: '2026-07-20'
name: Pepper
nav: Providers
network: true
overview: 'Pepper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Application, Food and Beverage, Distribution, and Wholesale.


  Pepper''s developer surface includes pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Pepper Plans Pricing
  plan_count: 1
  slug: pepper-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 24.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 25.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pepper/pepper-2026-09-02T151021.png
security:
- kind: domain-security
  name: Pepper Domain Security
  slug: pepper-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Pepper Trust Center
  slug: pepper-trust-center
  summary_line: trust center published
slug: pepper
tags:
- Company
- Application
- Food and Beverage
- Distribution
- Wholesale
- Order Management
- Artificial Intelligence
- ERP Integration
website: https://www.usepepper.com
---
