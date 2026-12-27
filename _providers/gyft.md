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
  url: https://gyft.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://business.gyft.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://business.gyft.com/developers/docs
- group: build
  title: ''
  type: SDKs
  url: https://business.gyft.com/developers/docs/?sdk=1
- group: operate
  title: ''
  type: Support
  url: https://support.gyft.com/
- group: start
  title: ''
  type: SignUp
  url: https://partner.gyft.com/#/enroll
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gyft.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gyft.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/gyft/packages/gyft-packages.yml
  title: ''
  type: Packages
  url: packages/gyft-packages.yml
- group: auth
  href: https://artifacts.apis.io/gyft/security/gyft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gyft-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gyft/llms/gyft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gyft-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gyft/terms/gyft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gyft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gyft/eligibility/gyft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gyft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gyft/ai-preferences/gyft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gyft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gyft/data-license/gyft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gyft-data-license.yml
created: '2026-07-17'
description: Gyft is a digital gift card platform and marketplace (a Fiserv / First Data company) for buying, sending, storing, and redeeming digital gift cards from more than 250 retail brands. Consumers use the Gyft web app and mobile apps to consolidate and manage gift cards, while businesses use the Gyft API and Gyft SDK to add digital gift cards to their own apps, websites, employee rewards, and incentive programs, and to place bulk corporate orders through Gyft Business. Developer and API access is provisioned to enrolled partners via the Gyft developer portal. Surfaced originally as a portfolio company of 500 Global and GV, and enriched here from Gyft's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gyft.png
layout: provider
modified: '2026-07-19'
name: Gyft
nav: Providers
network: true
overview: 'Gyft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gift Cards, Digital Gift Cards, Payments, and Rewards.


  Gyft''s developer surface includes documentation, support, signup flow, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 19.5
      score: 6.4
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gyft/gyft-2026-07-25T220450.png
security:
- kind: domain-security
  name: Gyft Domain Security
  slug: gyft-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: gyft
tags:
- Company
- Gift Cards
- Digital Gift Cards
- Payments
- Rewards
- Incentives
- Fintech
- E-Commerce
website: https://gyft.com
---
