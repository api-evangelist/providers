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
  href: https://artifacts.apis.io/gopillar/security/gopillar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gopillar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gopillar.com
- group: commercial
  title: ''
  type: Pricing
  url: https://gopillar.com/prices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gopillar.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/26055357
- group: start
  title: ''
  type: SignUp
  url: https://app.gopillar.com/designer_registration
- group: start
  title: ''
  type: Login
  url: https://app.gopillar.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gopillarnews.com/
- group: operate
  title: ''
  type: Support
  url: https://gopillar.com/#faq
- group: commercial
  href: https://artifacts.apis.io/gopillar/terms/gopillar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gopillar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gopillar/privacy/gopillar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gopillar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gopillar/eligibility/gopillar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gopillar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gopillar/ai-preferences/gopillar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gopillar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gopillar/data-license/gopillar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gopillar-data-license.yml
created: '2026-07-17'
description: GoPillar (operated by CoContest Italy Srl, Rome, Italy) is a crowdsourced architectural and interior design marketplace where homeowners, businesses, and small construction firms launch online design contests and receive dozens of proposals from a global community of 70,000+ registered architects and designers. Clients set a project timeline, brief the community, message participating designers, and select the winning concept, with follow-on one-to-one and offline executive-project services. GoPillar also runs GoPillar Academy, an e-learning platform offering professional BIM, 3D, and design courses plus custom corporate training for architecture and construction firms. GoPillar is a consumer/SMB web platform and does not publish a public developer API, SDKs, or developer documentation; this profile captures its public web identity and domain security posture for the API Evangelist network.
image: https://gopillar.com/wp-content/uploads/2024/09/Logo.png
layout: provider
modified: '2026-07-19'
name: GoPillar
nav: Providers
network: true
overview: 'GoPillar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Architecture, Interior Design, Design Marketplace, and Crowdsourcing.


  GoPillar''s developer surface includes pricing, signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/gopillar/gopillar-2026-07-25T220112.png
security:
- kind: domain-security
  name: GoPillar Domain Security
  slug: gopillar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gopillar
tags:
- Company
- Architecture
- Interior Design
- Design Marketplace
- Crowdsourcing
- Construction
- Real Estate
- E-Learning
website: https://gopillar.com
---
