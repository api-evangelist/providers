---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: EchoWare is Echodyne's software platform for MESA radar. It manages a network of Echodyne radars as a single radar instance with one Track ID per object, and supports headless operation in which a com
  name: EchoWare Radar Management and Data API
  slug: echoware
- description: The Echodyne Customer Portal is the login-gated distribution point for radar software, manuals, tools, the ATAK plugin and support. It runs on Salesforce Experience Cloud and publishes an anonymous Op
  name: Echodyne Customer Portal Identity (OpenID Connect)
  slug: portal-identity
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.echodyne.com/
- group: other
  title: ''
  type: Company
  url: https://www.echodyne.com/company
- group: docs
  title: ''
  type: Documentation
  url: https://www.echodyne.com/radar-systems/echoware
- group: operate
  title: ''
  type: Support
  url: https://www.echodyne.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://portal.echodyne.com/s/login/
- group: start
  title: ''
  type: Portal
  url: https://portal.echodyne.com/s/login/
- group: start
  title: ''
  type: Login
  url: https://portal.echodyne.com/s/login/
- group: company
  title: ''
  type: Blog
  url: https://www.echodyne.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.echodyne.com/privacy-policy
- group: build
  title: ''
  type: Library
  url: https://www.echodyne.com/library
- group: other
  title: ''
  type: Events
  url: https://www.echodyne.com/events
- group: company
  title: ''
  type: Careers
  url: https://www.echodyne.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/echodyne/
- group: agent
  href: https://artifacts.apis.io/echodyne/llms/echodyne-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echodyne-llms.txt
- group: agent
  href: https://artifacts.apis.io/echodyne/well-known/echodyne-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echodyne-well-known.yml
- group: auth
  href: https://artifacts.apis.io/echodyne/authentication/echodyne-authentication.yml
  title: ''
  type: Authentication
  url: authentication/echodyne-authentication.yml
- group: auth
  href: https://artifacts.apis.io/echodyne/scopes/echodyne-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/echodyne-scopes.yml
- group: auth
  href: https://artifacts.apis.io/echodyne/security/echodyne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echodyne-domain-security.yml
- group: design
  href: https://artifacts.apis.io/echodyne/conformance/echodyne-conformance.yml
  title: ''
  type: Conformance
  url: conformance/echodyne-conformance.yml
- group: design
  href: https://artifacts.apis.io/echodyne/lifecycle/echodyne-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/echodyne-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/echodyne/conventions/echodyne-conventions.yml
  title: ''
  type: Conventions
  url: conventions/echodyne-conventions.yml
- group: build
  href: https://artifacts.apis.io/echodyne/packages/echodyne-packages.yml
  title: ''
  type: Packages
  url: packages/echodyne-packages.yml
- group: build
  href: https://artifacts.apis.io/echodyne/integrations/_index.yml
  title: ''
  type: Integrations
  url: integrations/_index.yml
- group: other
  href: https://artifacts.apis.io/echodyne/privacy/echodyne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/echodyne-privacy-policy.yml
created: '2026-08-01'
description: Echodyne Corp is a Kirkland, Washington radar platform company that designs and manufactures metamaterials electronically scanned array (MESA) radar systems for defense, government, critical infrastructure protection, uncrewed aircraft systems (UAS), advanced air mobility (AAM) and autonomous platforms. Its product line spans the compact K-band EchoGuard 4D surveillance radar, the medium-range Ku-band EchoShield multi-mission 4D radar, the airborne EchoFlight radar, and EchoWare — the software platform that manages a network of radars as a single instance and exposes radar management and data output to external command-and-control systems. Radar data (range-Doppler spectrograms, detections, measurements, tracks and radar status) is delivered in a proprietary format over standard TCP/IP Gigabit and 10 Gbps Ethernet, with multiple data-rich output options available via API. Developer-facing material — API documentation, manuals, tooling and the ATAK plugin — is distributed through
  the login-gated Echodyne Customer Portal rather than a public developer portal, so no machine-readable OpenAPI, AsyncAPI or GraphQL contract is published on the open web.
image: https://cdn.prod.website-files.com/69148caed4c3689c36578812/69149528cc715e60ae698ce0_echodyne-logo.png
layout: provider
modified: '2026-08-01'
name: Echodyne
nav: Providers
network: true
overview: 'Echodyne is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Radar, Defense, Government, and Critical Infrastructure.


  Echodyne''s developer surface includes documentation, support, developer portal, engineering blog, authentication, and 19 more developer resources.'
random_paper: 7
scopes:
- name: Echodyne Scopes
  scope_count: 36
  slug: echodyne-scopes
  summary_line: 36 scopes · authorizationCode/implicit
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.3
      score: 26.5
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 22.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/echodyne/echodyne-2026-08-07T164712.png
security:
- kind: authentication
  name: Echodyne Authentication
  slug: echodyne-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Echodyne Domain Security
  slug: echodyne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: echodyne
tags:
- Company
- Radar
- Defense
- Government
- Critical Infrastructure
- Counter-UAS
- Drone Detection
- Sensors
- Situational Awareness
- Aerospace
- Hardware
- Public Safety
website: https://www.echodyne.com/
---
