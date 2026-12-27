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
  type: Blog
  url: https://www.meisterwerk.app/blog
- group: auth
  href: https://artifacts.apis.io/meisterwerk/security/meisterwerk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meisterwerk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meisterwerk.app
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meisterwerk.app/preise
- group: company
  title: ''
  type: Blog
  url: https://blog.meisterwerk.app/
- group: start
  title: ''
  type: SignUp
  url: https://eu.meisterwerk.app/register
- group: start
  title: ''
  type: Login
  url: https://eu.meisterwerk.app/login
- group: operate
  title: ''
  type: Support
  url: https://www.meisterwerk.app/kontakt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meisterwerk.app/allgemeine-geschaeftsbedingungen
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meisterwerk.app/datenschutz
- group: agent
  href: https://artifacts.apis.io/meisterwerk/llms/meisterwerk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meisterwerk-llms.txt
- group: commercial
  href: https://artifacts.apis.io/meisterwerk/terms/meisterwerk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meisterwerk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meisterwerk/privacy/meisterwerk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meisterwerk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meisterwerk/eligibility/meisterwerk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meisterwerk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/meisterwerk/data-license/meisterwerk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meisterwerk-data-license.yml
created: '2026-07-17'
description: Meisterwerk is a modular all-in-one SaaS platform for German-speaking (DACH) trades and craft businesses (Handwerk), built by MEISTERWERK APP GmbH in Berlin. It gives small and medium craft firms (1-50 employees) a single operating system for job and resource scheduling (Einsatzplanung), a native mobile app for iOS, Android and Windows, chronological job documentation with photos and chat, quoting and invoicing with e-invoice support, EU-compliant mobile time tracking with GPS, digital forms and signatures, absence/holiday planning, and configurable workflows. AI features (planning assistant, speech-to-text documentation and time entry, and the standalone "Frag Maxi" phone assistant) are built in. It integrates with lexoffice, sevdesk, bexio and orgaMAX accounting software; a public open interface (Offene Schnittstelle) is announced but not yet publicly documented. Over 8,000 active users; data is hosted on servers in Germany and the platform is GDPR (DSGVO) compliant.
image: https://eu.meisterwerk.app/icon.png
layout: provider
modified: '2026-10-06'
name: Meisterwerk
nav: Providers
network: true
overview: 'Meisterwerk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Trade, Handwerk, and Field Service Management.


  Meisterwerk''s developer surface includes engineering blog, pricing, signup flow, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/meisterwerk/meisterwerk-2026-08-07T172430.png
security:
- kind: domain-security
  name: Meisterwerk Domain Security
  slug: meisterwerk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meisterwerk
tags:
- Company
- Software-as-a-Service
- Trade
- Handwerk
- Field Service Management
- Scheduling
- Time Tracking
- Invoicing
- Construction
- Germany
- DACH
- Mobile
website: https://www.meisterwerk.app
---
