---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  url: https://atlascard.com/
- group: start
  title: ''
  type: Login
  url: https://app.atlascard.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlascard.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlascard.com/legal/privacy/
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/atlas
- group: agent
  href: https://artifacts.apis.io/atlascard/well-known/atlascard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlascard-well-known.yml
- group: auth
  href: https://artifacts.apis.io/atlascard/security/atlascard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlascard-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atlascard/llms/atlascard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlascard-llms.txt
- group: commercial
  href: https://artifacts.apis.io/atlascard/terms/atlascard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlascard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlascard/privacy/atlascard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlascard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlascard/eligibility/atlascard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlascard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlascard/ai-preferences/atlascard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlascard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlascard/data-license/atlascard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlascard-data-license.yml
created: '2026-07-17'
description: Atlas is a technology company (not a bank) that offers an invite-only luxury lifestyle membership built around a premium metal charge card, issued by Lead Bank. Membership pairs a CNC-milled steel Atlas Card with no preset spending limit and a concierge-driven mobile app that delivers curated restaurant reservations, luxury hotel bookings, access to sold-out concerts and sporting events, points-based travel rewards, and thousands of dollars in annual travel and lifestyle credits. Atlas Card is a consumer fintech product with a full monthly-payment charge structure and an annual membership fee; it does not publish a public developer API. Added to the API Evangelist network as a portfolio company of Kindred Ventures and enriched with the identity, well-known discovery, and domain-security surface it exposes publicly.
image: https://assets.atlascard.com/images/atlas-social-image.jpg
layout: provider
modified: '2026-07-18'
name: Atlas Card
nav: Providers
network: true
overview: Atlas Card is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Credit Cards, and Charge Card.
random_paper: 23
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlascard/atlascard-2026-07-25T201546.png
security:
- kind: domain-security
  name: Atlas Card Domain Security
  slug: atlascard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlascard
tags:
- Company
- Fintech
- Financial Services
- Credit Cards
- Charge Card
- Payments
- Rewards
- Concierge
- Luxury
- Consumer Finance
website: https://atlascard.com/
---
