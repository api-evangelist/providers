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
  url: https://www.scorebig.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scorebig.com/policies?policy=privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scorebig.com/policies
- group: operate
  title: ''
  type: Support
  url: https://www.scorebig.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.scorebig.com/faq
- group: auth
  href: https://artifacts.apis.io/scorebig-ticketnetwork/security/scorebig-ticketnetwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorebig-ticketnetwork-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/scorebig-ticketnetwork/terms/scorebig-ticketnetwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scorebig-ticketnetwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scorebig-ticketnetwork/privacy/scorebig-ticketnetwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scorebig-ticketnetwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scorebig-ticketnetwork/eligibility/scorebig-ticketnetwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scorebig-ticketnetwork-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scorebig-ticketnetwork/ai-preferences/scorebig-ticketnetwork-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scorebig-ticketnetwork-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scorebig-ticketnetwork/data-license/scorebig-ticketnetwork-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scorebig-ticketnetwork-data-license.yml
created: '2026-07-17'
description: ScoreBig is an online event-ticket resale marketplace owned by TicketNetwork, selling tickets to live sports, concert, and theater events with an emphasis on transparent, all-in pricing (no extra fees or hidden costs) and a money-back guarantee. Its parent, TicketNetwork, operates the Mercury Web Services API and Mercury Retail integration platform, an API-driven, real-time ticket-inventory feed offered to partners under contract. ScoreBig itself is a consumer storefront and does not publish a public developer API; Mercury is partner-gated behind a sales/onboarding contact form with a sandbox provided to approved integrators. This profile was surfaced as a portfolio company of Bain Capital Ventures and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scorebig-ticketnetwork.png
layout: provider
modified: '2026-07-21'
name: ScoreBig (TicketNetwork)
nav: Providers
network: true
overview: 'ScoreBig (TicketNetwork) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Ticketing, Marketplace, and Event.


  ScoreBig (TicketNetwork)''s developer surface includes support and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scorebig-ticketnetwork/scorebig-ticketnetwork-2026-09-02T154550.png
security:
- kind: domain-security
  name: ScoreBig (TicketNetwork) Domain Security
  slug: scorebig-ticketnetwork-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scorebig-ticketnetwork
tags:
- Company
- Commerce
- Ticketing
- Marketplace
- Event
- Live Events
- Resale
website: https://www.scorebig.com/
---
