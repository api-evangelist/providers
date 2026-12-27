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
- group: company
  title: ''
  type: Website
  url: https://www.glambot.com
- group: operate
  title: ''
  type: Support
  url: https://www.glambot.com/help
- group: company
  title: ''
  type: Blog
  url: https://blog.glambot.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glambot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glambot.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.glambot.com/register
- group: start
  title: ''
  type: Login
  url: https://www.glambot.com/login
- group: auth
  href: https://artifacts.apis.io/glambot/security/glambot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glambot-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/glambot/terms/glambot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glambot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glambot/privacy/glambot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glambot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glambot/eligibility/glambot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glambot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/glambot/data-license/glambot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glambot-data-license.yml
created: '2026-07-17'
description: Glambot is an online marketplace for buying and selling gently used and new makeup and beauty products. Shoppers can purchase discounted cosmetics from more than 100 brands including MAC, Urban Decay, Charlotte Tilbury, and Chanel across categories such as eyes, lashes, brows, face, cheeks, lips, skincare, palettes, and brushes, while sellers can mail in their unwanted makeup for cash payouts. Glambot operates a two-sided consumer resale platform and was surfaced as a portfolio company of 500 Global. The company does not currently publish a public API, SDK, developer portal, or MCP surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glambot.png
layout: provider
modified: '2026-07-19'
name: Glambot
nav: Providers
network: true
overview: 'Glambot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Cosmetics, Makeup, and Marketplace.


  Glambot''s developer surface includes support, engineering blog, signup flow, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.48
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glambot/glambot-2026-07-25T215850.png
security:
- kind: domain-security
  name: Glambot Domain Security
  slug: glambot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glambot
tags:
- Company
- Beauty
- Cosmetics
- Makeup
- Marketplace
- E-Commerce
- Resale
- Consumer
website: https://www.glambot.com
---
