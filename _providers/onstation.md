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
  type: BlogRSS
  url: https://www.onstationapp.com/blog?format=rss
- group: company
  title: ''
  type: Website
  url: https://onstationapp.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.onstationapp.com/integrations
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.onstationapp.com
- group: company
  title: ''
  type: Blog
  url: https://www.onstationapp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onstationapp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.onstation.us/signup
- group: start
  title: ''
  type: Login
  url: https://portal.onstation.us/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onstationapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onstationapp.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.onstationapp.com/contact-us
- group: auth
  href: https://artifacts.apis.io/onstation/security/onstation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onstation-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/onstation/terms/onstation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onstation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onstation/privacy/onstation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onstation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onstation/eligibility/onstation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onstation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onstation/ai-preferences/onstation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onstation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onstation/data-license/onstation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onstation-data-license.yml
created: '2026-07-17'
description: OnStation is a digital stationing platform for road and highway construction projects, replacing paper station logs and manual chaining with GPS-based field documentation. Its iOS and Android mobile app lets crews, inspectors, and project managers identify exact station locations, drop and share flags, capture timestamped photos and notes, and complete forms in the field without extra hardware. A cloud Data Portal aggregates that field documentation into searchable, exportable DOT-ready reports for compliance and dispute resolution, while Active Worksite alerts drivers through Waze and OEM systems when crews are working. OnStation offers pre-built integrations with construction and survey systems including HCSS HeavyJob, Trimble and Bad Elf GNSS receivers, TransTech density gauges, FleetWatcher e-ticketing, and ESRI GIS, but does not currently publish a public developer API. Backed by Insight Partners and Techstars.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onstation.png
layout: provider
modified: '2026-10-06'
name: OnStation
nav: Providers
network: true
overview: 'OnStation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Road Construction, Field Documentation, and Stationing.


  OnStation''s developer surface includes engineering blog, pricing, signup flow, support, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 10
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
  previous_composite: 13.6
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
screenshot: https://apis.io/screenshots/onstation/onstation-2026-08-07T190420.png
security:
- kind: domain-security
  name: OnStation Domain Security
  slug: onstation-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onstation
tags:
- Company
- Construction
- Road Construction
- Field Documentation
- Stationing
- Geospatial
- GPS
- Construction Technology
website: https://onstationapp.com/
---
