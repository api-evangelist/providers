---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time balloon telemetry feed delivered over WebSocket via the Urban Sky SDK (JavaScript and Python, distributed by CDN loader from sdk.atmosys.com), with balloon and unassigned-device location upd
  name: Urban Sky SDK (Real-time Balloon Telemetry)
  slug: urban-sky-sdk-real-time-balloon-telemetry
artifact_total: 6
asyncapis:
- description: 'Real-time balloon telemetry feed delivered over WebSocket by the Urban Sky SDK (JavaScript and Python). Clients authenticate with an organization-scoped API token and receive push updates for balloon '
  name: Urban Sky Real-time Balloon Telemetry
  slug: urban-sky-telemetry-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://urbansky.com/
- group: company
  title: ''
  type: About
  url: https://urbansky.com/company/about
- group: company
  title: ''
  type: Blog
  url: https://urbansky.com/news
- group: company
  title: ''
  type: Careers
  url: https://urbansky.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://urbansky.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urbansky.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urbansky.com/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/urban-sky-strato
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urban-sky
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.urbansky.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.urbansky.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.urbansky.com/api/javascript.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.urbansky.com/guide/getting-started.html
- group: build
  href: https://artifacts.apis.io/urban-sky/packages/urban-sky-packages.yml
  title: ''
  type: Packages
  url: packages/urban-sky-packages.yml
- group: build
  href: https://artifacts.apis.io/urban-sky/packages/urban-sky-packages.yml
  title: ''
  type: SDKs
  url: packages/urban-sky-packages.yml
- group: auth
  href: https://artifacts.apis.io/urban-sky/authentication/urban-sky-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urban-sky-authentication.yml
- group: start
  href: https://artifacts.apis.io/urban-sky/sandbox/urban-sky-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/urban-sky-sandbox.yml
- group: design
  href: https://artifacts.apis.io/urban-sky/errors/urban-sky-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/urban-sky-error-codes.yml
- group: design
  href: https://artifacts.apis.io/urban-sky/conventions/urban-sky-conventions.yml
  title: ''
  type: Conventions
  url: conventions/urban-sky-conventions.yml
- group: docs
  href: https://artifacts.apis.io/urban-sky/asyncapi/urban-sky-telemetry-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/urban-sky-telemetry-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/urban-sky/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/urban-sky/llms/urban-sky-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urban-sky-llms.txt
- group: auth
  href: https://artifacts.apis.io/urban-sky/security/urban-sky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urban-sky-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/urban-sky/terms/urban-sky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/urban-sky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/urban-sky/privacy/urban-sky-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/urban-sky-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/urban-sky/eligibility/urban-sky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/urban-sky-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/urban-sky/ai-preferences/urban-sky-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/urban-sky-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/urban-sky/data-license/urban-sky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/urban-sky-data-license.yml
created: '2026-07-17'
description: Urban Sky is a Denver-based aerospace company, founded in 2016, that designs and operates reusable stratospheric microballoons for high-altitude remote sensing, persistent aerial surveillance, communications relay, and atmospheric data collection. Its balloons launch in under five minutes, float at 61,000-75,000 feet for multi-day missions, and carry the modular Wallabee payload platform with RGB, VNIR, and LWIR thermal sensors delivering 10cm-resolution imagery with real-time downlink. Through its Atmosys software platform, Urban Sky publishes an SDK for developers (JavaScript and Python, delivered via CDN loader) that streams real-time balloon telemetry over WebSocket and provides mission imagery access, serving defense and intelligence, commercial monitoring, and science and weather markets. Urban Sky is a Techstars portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urban-sky.png
layout: provider
modified: '2026-07-21'
name: Urban Sky
nav: Providers
network: true
overview: 'Urban Sky is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Stratospheric Balloons, Remote Sensing, and Earth Observation.


  The Urban Sky catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Urban Sky''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, sandbox, and 22 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 34.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.8
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/urban-sky/urban-sky-2026-09-02T165154.png
security:
- kind: authentication
  name: Urban Sky Authentication
  slug: urban-sky-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Urban Sky Domain Security
  slug: urban-sky-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Urban Sky AI Assistant Guide (provider-published prompts)
  slug: urban-sky-ai-assistant-guide
  url: https://artifacts.apis.io/urban-sky/skills/urban-sky-ai-assistant-guide.md
- name: Receive real-time balloon telemetry from Urban Sky
  slug: urban-sky-receive-balloon-telemetry
  url: https://artifacts.apis.io/urban-sky/skills/urban-sky-receive-balloon-telemetry.md
slug: urban-sky
tags:
- Company
- Aerospace
- Stratospheric Balloons
- Remote Sensing
- Earth Observation
- Aerial Imagery
- Telemetry
- Defense
- Weather
- Real-Time
website: https://urbansky.com/
---
