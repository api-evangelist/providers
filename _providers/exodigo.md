---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  url: https://www.exodigo.com/
- group: company
  title: ''
  type: About
  url: https://www.exodigo.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.exodigo.com/insights
- group: company
  title: ''
  type: Press
  url: https://www.exodigo.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.exodigo.com/connect
- group: operate
  title: ''
  type: Contact
  url: https://www.exodigo.com/connect
- group: company
  title: ''
  type: Careers
  url: https://www.exodigo.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exodigo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exodigo.com/privacy
- group: other
  title: ''
  type: Accessibility
  url: https://www.exodigo.com/accessibility
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exodigo
- group: learn
  title: ''
  type: Youtube
  url: https://www.youtube.com/channel/UCs4sMAUtXiIXsjpq6zKVNRw
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/life.at.exodigo/
- group: agent
  href: https://artifacts.apis.io/exodigo/llms/exodigo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exodigo-llms.txt
- group: agent
  href: https://artifacts.apis.io/exodigo/well-known/exodigo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exodigo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/exodigo/security/exodigo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exodigo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/exodigo/terms/exodigo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exodigo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exodigo/privacy/exodigo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exodigo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exodigo/eligibility/exodigo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exodigo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/exodigo/ai-preferences/exodigo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/exodigo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/exodigo/data-license/exodigo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exodigo-data-license.yml
created: '2026-08-04'
description: Exodigo is a subsurface intelligence company that maps what is underground and above ground without digging. Founded in 2021 by former Israeli intelligence officers and headquartered in the San Francisco Bay Area, it fuses ground-penetrating radar, electromagnetic (TDEM/FDEM), magnetic gradiometry and electrical sensing with GPS-RTK positioning, then processes the combined signal with AI to produce geolocated 3D maps of buried utilities, foundations and geotechnical conditions. Products span ExoInfo remote data intelligence (AI compilation of public records, engineering documents and imagery), on-site reality capture, AI engineering and digitization, and utility relocation services. Deliverables are handed to customers as GIS and CAD artifacts (Esri ArcGIS, AutoCAD, BIM) and through a client portal rather than a public developer API — as of this profiling pass Exodigo publishes no developer portal, API documentation, OpenAPI/AsyncAPI specification, SDK or MCP server. Customers
  include LA Metro, Caltrans, National Grid, VINCI Construction and state DOTs.
image: https://www.exodigo.com/og-default.png
layout: provider
modified: '2026-08-04'
name: Exodigo
nav: Providers
network: true
overview: 'Exodigo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Subsurface, Underground Mapping, Geophysics, and Infrastructure.


  Exodigo''s developer surface includes engineering blog, support, YouTube channel, and 18 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 13.2
      score: 8.5
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exodigo/exodigo-2026-08-07T165107.png
security:
- kind: domain-security
  name: Exodigo Domain Security
  slug: exodigo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: exodigo
tags:
- Company
- Subsurface
- Underground Mapping
- Geophysics
- Infrastructure
- Construction
- Utilities
- Geospatial
- Artificial Intelligence
- Engineering Services
website: https://www.exodigo.com/
---
