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
  href: https://artifacts.apis.io/highstock/security/highstock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highstock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.highstock.com/
- group: company
  title: ''
  type: Blog
  url: https://www.highstock.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.highstock.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.highstock.com/apply
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.highstock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.highstock.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.highstock.com/careers
- group: commercial
  href: https://artifacts.apis.io/highstock/terms/highstock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/highstock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/highstock/privacy/highstock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/highstock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/highstock/eligibility/highstock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/highstock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/highstock/ai-preferences/highstock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/highstock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/highstock/data-license/highstock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/highstock-data-license.yml
created: '2026-07-17'
description: Highstock is a private, AI-native wholesale marketplace that connects consumer brands holding excess or unsold inventory with a vetted network of global business buyers. Focused initially on beauty and personal care, the platform lets brands convert surplus stock into cash while protecting brand value and channel privacy, and gives buyers access to authentic inventory directly from brands at exclusive pricing, with centralized order management and flexible payment terms. The company reports 50+ beauty and personal care brands, 100+ wholesale buyers, $100M+ in listed inventory, and more than 1M pounds of product diverted from landfill, with offices in New York (US) and Gurgaon (India). Highstock does not currently publish a public API or developer program; this profile captures its public web identity and domain-security posture. Added to the API Evangelist network as a portfolio lead for enrichment.
image: https://highstock-us.s3.us-east-1.amazonaws.com/H+logo+square.png
layout: provider
modified: '2026-07-19'
name: Highstock
nav: Providers
network: true
overview: 'Highstock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Wholesale, Inventory, and E-Commerce.


  Highstock''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highstock/highstock-2026-07-25T221208.png
security:
- kind: domain-security
  name: Highstock Domain Security
  slug: highstock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: highstock
tags:
- Company
- Marketplace
- Wholesale
- Inventory
- E-Commerce
- Retail
- Beauty
- B2B
- Artificial Intelligence
- Sustainability
website: https://www.highstock.com/
---
