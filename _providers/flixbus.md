---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The partner-facing Flix API, published through the Flix Developer Portal. Documentation covers API references, getting-started guides, changelogs and example Postman collections for Flix distribution '
  name: Flix API
  slug: flix-api
- description: First-party GTFS Schedule feeds published by FlixMobility Tech GmbH covering the FlixBus and FlixTrain networks. Three anonymous, unauthenticated regional archives are served from gtfs.gis.flix.tech —
  name: Flix GTFS Schedule Feeds
  slug: flix-gtfs-schedule-feeds
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/flixbus/security/flixbus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flixbus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flixbus/security/flixbus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flixbus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flixbus/well-known/flixbus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flixbus-security.txt
- group: agent
  href: https://artifacts.apis.io/flixbus/well-known/flixbus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flixbus-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flixbus/authentication/flixbus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flixbus-authentication.yml
- group: design
  href: https://artifacts.apis.io/flixbus/conformance/flixbus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flixbus-conformance.yml
- group: design
  href: https://artifacts.apis.io/flixbus/lifecycle/flixbus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flixbus-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/flixbus/packages/flixbus-packages.yml
  title: ''
  type: Packages
  url: packages/flixbus-packages.yml
- group: agent
  href: https://artifacts.apis.io/flixbus/llms/flixbus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flixbus-llms.txt
- group: company
  title: ''
  type: Website
  url: https://global.flixbus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.api.flixbus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.api.flixbus.com/
- group: start
  title: ''
  type: SignUp
  url: https://global.flixbus.com/company/partners/affiliate-partners
- group: operate
  title: ''
  type: Support
  url: https://help.flixbus.com/
- group: company
  title: ''
  type: Blog
  url: https://corporate.flix.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flix-tech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://global.flixbus.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://global.flixbus.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://global.flixbus.com/responsible-disclosure
- group: commercial
  href: https://artifacts.apis.io/flixbus/terms/flixbus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flixbus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flixbus/privacy/flixbus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flixbus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flixbus/eligibility/flixbus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flixbus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flixbus/ai-preferences/flixbus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flixbus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flixbus/data-license/flixbus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flixbus-data-license.yml
created: '2026-08-04'
description: 'FlixBus is the long-distance coach brand of Flix SE (formerly FlixMobility), a Munich-headquartered mobility provider that also operates FlixTrain in Europe and Greyhound in North America. Flix runs an asset-light model: it owns the brand, network planning, pricing, distribution and technology while regional bus partners operate the vehicles. Its technology surface is split in two. A partner-facing Flix API is published through the Flix Developer Portal at developer.api.flixbus.com — a Redocly-based catalogue of API references, getting-started guides, changelogs and downloadable Postman collections — but the portal is gated behind Microsoft Entra ID (Azure AD) sign-in and the underlying gateway at global.api.flixbus.com rejects anonymous requests, so no machine-readable OpenAPI is reachable without a distribution-partner agreement (requested via online-distribution@flixbus.com). Publicly and anonymously, Flix does publish schedule data as first-party GTFS Schedule feeds for
  Europe, the United States and Great Britain from gtfs.gis.flix.tech, refreshed regularly and licensed ODbL-1.0 through national open-data portals.'
image: https://cdn-cf.cms.flixbus.com/drupal-assets/ogimage/flixbus.png
layout: provider
modified: '2026-08-04'
name: FlixBus
nav: Providers
network: true
overview: 'FlixBus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Travel, Mobility, and Bus.


  FlixBus'' developer surface includes authentication, documentation, signup flow, support, engineering blog, and 19 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 13.3
      score: 29.8
      weight: 0.15
    base: 22.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 25.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flixbus/flixbus-2026-08-07T165346.png
security:
- kind: authentication
  name: FlixBus Authentication
  slug: flixbus-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: FlixBus Domain Security
  slug: flixbus-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FlixBus Vulnerability Disclosure
  slug: flixbus-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: flixbus
tags:
- Company
- Transportation
- Travel
- Mobility
- Bus
- Rail
- Ticketing
- GTFS
- Open Data
- Distribution
website: https://global.flixbus.com/
---
