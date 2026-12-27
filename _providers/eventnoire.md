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
  href: https://artifacts.apis.io/eventnoire/security/eventnoire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventnoire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventnoire.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.eventnoire.com
- group: start
  title: ''
  type: SignUp
  url: https://partner.eventnoire.com/sign-up-and-create-organizer-account
- group: start
  title: ''
  type: Login
  url: https://events.eventnoire.com/login
- group: operate
  title: ''
  type: Support
  url: https://info.eventnoire.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.eventnoire.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventnoirehq.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/eventnoire/terms/eventnoire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventnoire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventnoire/privacy/eventnoire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventnoire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventnoire/eligibility/eventnoire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventnoire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventnoire/ai-preferences/eventnoire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventnoire-ai-preferences.yml
created: '2026-07-17'
description: Eventnoire is an event discovery and ticketing platform centered on Black culture, helping attendees find and buy tickets to concerts, festivals, parties, and community events while giving organizers tools to create and manage events, sell tickets, and grow their audiences. A Techstars-backed company, Eventnoire runs consumer discovery at eventnoire.com alongside an organizer/partner portal and a culture-focused blog. It currently exposes no public developer API, so this profile captures the company's public web surface (blog, legal, organizer sign-up, attendee login, support) and its domain security posture.
image: https://www.eventnoire.com/assets/shared/logo_og_eventNoire-50e43534b0f283f09bf66bb5aa693f5be97b796ceefa6e703f955f94c8278288.png
layout: provider
modified: '2026-07-19'
name: Eventnoire
nav: Providers
network: true
overview: 'Eventnoire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Ticketing, Event Discovery, and Event Management.


  Eventnoire''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.2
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
screenshot: https://apis.io/screenshots/eventnoire/eventnoire-2026-07-25T213716.png
security:
- kind: domain-security
  name: Eventnoire Domain Security
  slug: eventnoire-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eventnoire
tags:
- Company
- Event
- Ticketing
- Event Discovery
- Event Management
- Culture
- Consumer
website: https://eventnoire.com/
---
