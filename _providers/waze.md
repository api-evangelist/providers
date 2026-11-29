---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-11-28'
api_count: 4
apis:
- description: URL-invocation API to open the Waze app from an external link to locate an address, drop a pin, or start navigation. Query params include ll (lat,lon), q (search), navigate, z (zoom), favorite, and av
  name: Waze Deep Links
  slug: waze-deep-links
- description: Embeddable client-side component that renders the interactive Waze Live Map inside a web page via an <iframe>, with zoom, lat, lon, pin, and desc parameters. No authentication required.
  name: Waze iFrame (Live Map)
  slug: waze-iframe-live-map
- description: 'Partner data-exchange for road closures, incidents, and working vehicles using CIFS (preferred), WZDx, DATEX II, or ESRI formats; Waze returns a partner-specific JSON alerts feed. Provisioned through '
  name: Waze for Cities Data Feeds
  slug: waze-for-cities-data-feeds
- description: Partner-gated SDK for transportation apps to add ETA and routing points and trip-data collection using Waze real-time traffic and location data.
  name: Waze Transport SDK
  slug: waze-transport-sdk
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/waze/hosts/waze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waze-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.waze.com/sdk
- group: start
  title: ''
  type: Login
  url: https://www.waze.com/_user/login/multidevice/initiation?redirect=
- group: company
  title: ''
  type: Website
  url: https://waze.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/waze
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/waze
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/waze/deeplinks
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/waze/partners
- group: operate
  title: ''
  type: Community
  url: https://www.waze.com/discuss/
- group: company
  title: ''
  type: Blog
  url: https://blog.waze.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waze.com/en/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waze.com/en/legal/privacy
- group: auth
  href: https://artifacts.apis.io/waze/authentication/waze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waze-authentication.yml
- group: design
  href: https://artifacts.apis.io/waze/conventions/waze-conventions.yml
  title: ''
  type: Conventions
  url: conventions/waze-conventions.yml
- group: design
  href: https://artifacts.apis.io/waze/components/waze-components.yml
  title: ''
  type: Components
  url: components/waze-components.yml
- group: auth
  href: https://artifacts.apis.io/waze/security/waze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waze-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/waze/security/waze-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/waze-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/waze/security/waze-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/waze-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/waze/well-known/waze-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waze-well-known.yml
- group: auth
  href: https://artifacts.apis.io/waze/well-known/waze-well-known.yml
  title: ''
  type: SecurityTxt
  url: well-known/waze-well-known.yml
- group: other
  href: https://artifacts.apis.io/waze/privacy/waze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/waze-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/waze/terms/waze-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/waze-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/waze/eligibility/waze-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/waze-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/waze/ai-preferences/waze-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/waze-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/waze/data-license/waze-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/waze-data-license.yml
coverage:
  checked: '2026-11-12'
  detail: Waze publishes only URL-invocation contracts (Deep Links, iFrame) openly; its data feeds and Transport/Audio SDKs are provisioned through the Waze Partner Hub and no OpenAPI, AsyncAPI, MCP or llms.txt is served on waze.com, embed.waze.com or developers.google.com/waze.
  evidence:
  - status: 200
    url: https://developers.google.com/waze/deeplinks
  - status: 200
    url: https://www.waze.com/sdk
  - status: 404
    url: https://developers.google.com/waze/llms.txt
  reason: partner-login
  state: gated
created: '2026-07-17'
description: Waze is a Google-owned, community-driven navigation and real-time traffic application. Its developer surface is not a self-service JSON REST API but a set of public URL-invocation and embed contracts plus partner-gated data and SDK programs. Waze Deep Links open the Waze app from a URL to locate an address, drop a pin, or start turn-by-turn navigation; the Waze iFrame embeds the interactive Live Map in any web page; Waze for Cities Data Feeds let agencies exchange road-closure, incident, and working-vehicle data (CIFS, WZDx, DATEX II, ESRI) and receive a partner-specific JSON alerts feed; the Waze Transport SDK gives transportation apps ETA/routing and trip-data collection; and the Waze Audio Kit surfaces audio content in-drive. Developer documentation is hosted on Google for Developers at developers.google.com/waze and partner programs are provisioned through the Waze Partner Hub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/waze.png
layout: provider
modified: '2026-11-12'
name: Waze
nav: Providers
network: true
overview: 'Waze is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Navigation, Maps, and Traffic.


  Waze''s developer surface includes documentation, getting-started guide, support, engineering blog, authentication, and 20 more developer resources.'
random_paper: 23
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 27.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.0
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 29.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/waze/waze-2026-09-02T170520.png
security:
- kind: authentication
  name: Waze Authentication
  slug: waze-authentication
  summary_line: none/partner-provisioned · 2 schemes
- kind: domain-security
  name: Waze Domain Security
  slug: waze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Waze Vulnerability Disclosure
  slug: waze-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: waze
tags:
- Company
- Mobility
- Navigation
- Maps
- Traffic
- Location
- Transportation
- Smart Cities
website: https://waze.com
---
