---
access_model:
  confidence: medium
  label: Sales-led with public documentation
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://docs.knotch.it/
  - https://help.knotch.com/en/articles/159-events-api-v11-technical-overview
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://events.knotch.it
  baseurl_source: declared
  description: Server-side conversion event ingestion. Accepts batches of up to 100 events over HTTPS with Bearer authentication, so conversions that happen off-site (CRM milestones such as ClosedWon, BecameSQL or R
  name: Knotch Events API
  slug: events-api
- description: 'Browser-side JavaScript API exposed by the Knotch tag for controlling Measurement Units on a page at runtime: Knotch.addUnit(), Knotch.removeUnit(), Knotch.setFocus(), Knotch.enableUnit(), Knotch.disa'
  name: Knotch Measurement Unit API
  slug: unit-api
- description: HTTP beacon endpoint for signalling arbitrary events from a web page — conversion events, site journey steps and visitor signals. A single GET to the collection host with account_id, event and optiona
  name: Knotch Event Pixel
  slug: event-pixel
- description: 'Publisher traffic verification tag, a component of Knotch Blueprint. A single script element carrying a data-kvpid attribute, fired once on document onLoad, collecting page views, unique visitors and '
  name: Knotch Verification Pixel
  slug: verification-pixel
- baseURL: https://events.knotch.it
  baseurl_source: declared
  description: The Health API from Knotch — 1 operation(s) for health.
  name: Knotch Health API
  slug: knotch-health-api
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://knotch.com/
- group: company
  title: knotch.it
  type: Website
  url: https://knotch.it
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.knotch.it/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.knotch.it/
- group: docs
  title: ''
  type: APIReference
  url: https://help.knotch.com/en/articles/159-events-api-v11-technical-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://help.knotch.com/en/collections/1-getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.knotch.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.knotch.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knotch.com/legal/privacy-policy
- group: docs
  href: https://artifacts.apis.io/knotch/openapi/knotch-events-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/knotch-events-api-openapi.yml
- group: auth
  href: https://artifacts.apis.io/knotch/authentication/knotch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knotch-authentication.yml
- group: design
  href: https://artifacts.apis.io/knotch/conventions/knotch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knotch-conventions.yml
- group: design
  href: https://artifacts.apis.io/knotch/conventions/knotch-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/knotch-conventions.yml
- group: design
  href: https://artifacts.apis.io/knotch/errors/knotch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knotch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knotch/data-model/knotch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knotch-data-model.yml
- group: design
  href: https://artifacts.apis.io/knotch/conformance/knotch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knotch-conformance.yml
- group: design
  href: https://artifacts.apis.io/knotch/lifecycle/knotch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/knotch-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/knotch/sandbox/knotch-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/knotch-sandbox.yml
- group: design
  href: https://artifacts.apis.io/knotch/components/knotch-components.yml
  title: ''
  type: Components
  url: components/knotch-components.yml
- group: build
  href: https://artifacts.apis.io/knotch/packages/knotch-packages.yml
  title: ''
  type: Packages
  url: packages/knotch-packages.yml
- group: commercial
  href: https://artifacts.apis.io/knotch/plans/knotch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knotch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/knotch/rate-limits/knotch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knotch-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/knotch/overlays/knotch-events-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/knotch-events-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/knotch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/knotch/security/knotch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knotch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/knotch/llms/knotch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knotch-llms.txt
- group: other
  href: https://artifacts.apis.io/knotch/privacy/knotch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knotch-privacy-policy.yml
created: '2026-07-17'
description: 'Knotch is a New York-based content intelligence company founded by Anda Gansca and Aron Tzimas. Its Knotch One platform measures and optimizes owned-content performance for enterprise marketing teams, and its newer product, Ace, is positioned as AI experience infrastructure for the conversational web: it ingests a brand''s existing web properties, content hubs, video and feeds, atomizes them into modular content units tagged by topic, audience, funnel stage and intent, then composes adaptive page experiences for human visitors while emitting structured, citable content for AI agents and answer engines. Named enterprise customers include Google, Deloitte, Ally, Zillow, Cox Automotive, GEICO, Synchrony, Square, Dropbox, FOX and Chime. Knotch does publish a developer surface, on two hosts that are not linked from the marketing site: docs.knotch.it documents the browser-side Measurement Unit API, Event Pixel and Verification Pixel, and help.knotch.com documents the server-side
  Knotch Events API v1.1, which accepts batched conversion events over HTTPS with Bearer authentication and is backed by a live OpenAPI 3.1.0 definition served at https://events.knotch.it/openapi.json. Credentials are issued by Client Success rather than self-service, and no pricing, status page, changelog, SDK or public GitHub organization is published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/knotch.png
layout: provider
modified: '2026-08-13'
name: Knotch
nav: Providers
network: true
overview: 'Knotch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Events API, Health API, and 3 more. Tagged areas include Company, Content Intelligence, Content Marketing, Analytics, and Artificial Intelligence.


  The Knotch catalog on APIs.io includes 1 Spectral governance ruleset.


  Knotch''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, and 21 more developer resources.'
plans:
- name: Knotch Plans Pricing
  plan_count: 0
  slug: knotch-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Knotch Rate Limits
  slug: knotch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Knotch API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: knotch-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.23
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 39.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/knotch/knotch-2026-07-25T224004.png
security:
- kind: authentication
  name: Knotch Authentication
  slug: knotch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Knotch Domain Security
  slug: knotch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Instrument a page with the Knotch Measurement Unit
  slug: knotch-instrument-measurement-unit
  url: https://artifacts.apis.io/knotch/skills/knotch-instrument-measurement-unit.md
- name: Send conversion events to Knotch
  slug: knotch-send-conversion-events
  url: https://artifacts.apis.io/knotch/skills/knotch-send-conversion-events.md
slug: knotch
tags:
- Company
- Content Intelligence
- Content Marketing
- Analytics
- Artificial Intelligence
- Personalization
- Marketing Technology
- Agentic Web
- Conversion Tracking
- Attribution
- Event Ingestion
- Web Analytics
website: https://knotch.com/
---
