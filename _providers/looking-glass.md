---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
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
    operation_distinctiveness: distinct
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
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://localhost:33334/
  baseurl_source: declared
  description: Playlists that auto-play when Bridge starts
  name: Looking Glass Autostart API
  slug: looking-glass-autostart-api
- baseURL: http://localhost:33334/
  baseurl_source: declared
  description: Enumerate connected Looking Glass displays
  name: Looking Glass Devices API
  slug: looking-glass-devices-api
- baseURL: http://localhost:33334/
  baseurl_source: declared
  description: Multi-user Bridge sessions (orchestrations)
  name: Looking Glass Orchestration API
  slug: looking-glass-orchestration-api
- baseURL: http://localhost:33334/
  baseurl_source: declared
  description: Transport controls for the Bridge media player
  name: Looking Glass Playback API
  slug: looking-glass-playback-api
- baseURL: http://localhost:33334/
  baseurl_source: declared
  description: Create, edit and delete hologram playlists
  name: Looking Glass Playlist API
  slug: looking-glass-playlist-api
- baseURL: http://localhost:33334/
  baseurl_source: declared
  description: Bridge and API version information
  name: Looking Glass Version API
  slug: looking-glass-version-api
artifact_total: 17
collections:
- collection_type: open
  name: Looking Glass Bridge Autostart API
  slug: open-looking-glass-autostart-api
- collection_type: open
  name: Looking Glass Bridge Autostart Devices API
  slug: open-looking-glass-devices-api
- collection_type: open
  name: Looking Glass Bridge Autostart Orchestration API
  slug: open-looking-glass-orchestration-api
- collection_type: open
  name: Looking Glass Bridge Autostart Playback API
  slug: open-looking-glass-playback-api
- collection_type: open
  name: Looking Glass Bridge Autostart Playlist API
  slug: open-looking-glass-playlist-api
- collection_type: open
  name: Looking Glass Bridge Autostart Version API
  slug: open-looking-glass-version-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.lookingglassfactory.com/rss/
- group: company
  title: ''
  type: Website
  url: https://lookingglassfactory.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lookingglassfactory.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lookingglassfactory.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lookingglassfactory.com/software/looking-glass-bridge-sdk/web-application-integration
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Looking-Glass
- group: company
  title: ''
  type: Blog
  url: https://blog.lookingglassfactory.com
- group: commercial
  title: ''
  type: Pricing
  url: https://checkout.lookingglassfactory.com
- group: start
  title: ''
  type: SignUp
  url: https://blocks.glass
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lookingglassfactory.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lookingglassfactory.com/privacy-policy
- group: docs
  href: https://artifacts.apis.io/looking-glass/openapi/_original/looking-glass-bridge-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/looking-glass-bridge-openapi.yml
- group: other
  href: https://artifacts.apis.io/looking-glass/overlays/looking-glass-bridge-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/looking-glass-bridge-overlay.yaml
- group: build
  href: https://artifacts.apis.io/looking-glass/packages/looking-glass-packages.yml
  title: ''
  type: Packages
  url: packages/looking-glass-packages.yml
- group: build
  href: https://artifacts.apis.io/looking-glass/packages/looking-glass-packages.yml
  title: ''
  type: SDKs
  url: packages/looking-glass-packages.yml
- group: agent
  href: https://artifacts.apis.io/looking-glass/mcp/looking-glass-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/looking-glass-mcp.yml
- group: agent
  href: https://artifacts.apis.io/looking-glass/llms/looking-glass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/looking-glass-llms.txt
- group: auth
  href: https://artifacts.apis.io/looking-glass/authentication/looking-glass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/looking-glass-authentication.yml
- group: design
  href: https://artifacts.apis.io/looking-glass/conventions/looking-glass-conventions.yml
  title: ''
  type: Conventions
  url: conventions/looking-glass-conventions.yml
- group: design
  href: https://artifacts.apis.io/looking-glass/conformance/looking-glass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/looking-glass-conformance.yml
- group: design
  href: https://artifacts.apis.io/looking-glass/data-model/looking-glass-data-model.yml
  title: ''
  type: DataModel
  url: data-model/looking-glass-data-model.yml
- group: agent
  href: https://artifacts.apis.io/looking-glass/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/looking-glass/security/looking-glass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/looking-glass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/looking-glass/security/looking-glass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/looking-glass-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://lookingglassfactory.com/product-security-policy
- group: commercial
  href: https://artifacts.apis.io/looking-glass/terms/looking-glass-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/looking-glass-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/looking-glass/privacy/looking-glass-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/looking-glass-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/looking-glass/eligibility/looking-glass-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/looking-glass-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/looking-glass/ai-preferences/looking-glass-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/looking-glass-ai-preferences.yml
created: '2026-07-17'
description: 'Looking Glass Factory builds light field (holographic) displays — group-viewable 3D screens ranging from the pocket-sized Looking Glass Go to 16", 27", 32" and 65" panels — plus the software that drives them. For developers, the core surface is Looking Glass Bridge: a local runtime that exposes an HTTP REST API on http://localhost:33334/ for enumerating connected displays, opening the media player, building playlists of Quilt and RGBD holograms, and controlling playback. Around it Looking Glass ships official client libraries — the typesafe bridge.js (@lookingglass/bridge), a WebXR polyfill (@lookingglass/webxr) that targets the displays from any WebXR framework, a Python Bridge SDK, the legacy HoloPlay Core C/C++/C# SDK, and engine plugins for Unity, Unreal and Blender. Looking Glass Blocks (blocks.glass) hosts holograms on the internet. The company is backed by Uncork Capital and headquartered in Brooklyn, New York.'
image: https://lookingglassfactory.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Looking Glass
nav: Providers
network: true
overview: 'Looking Glass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Autostart API, Devices API, Orchestration API, and 3 more. Tagged areas include Company, Holographic Displays, Light Field, 3D, and Developer Tools.


  The Looking Glass catalog on APIs.io includes 1 Spectral governance ruleset.


  Looking Glass'' developer surface includes documentation, API reference, engineering blog, pricing, signup flow, authentication, and 23 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Looking Glass API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: looking-glass-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.9
  coverage:
    artifact_dirs: 26
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 41.3
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/looking-glass/looking-glass-2026-07-25T225514.png
security:
- kind: authentication
  name: Looking Glass Authentication
  slug: looking-glass-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Looking Glass Domain Security
  slug: looking-glass-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Looking Glass Vulnerability Disclosure
  slug: looking-glass-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: Cast a hologram to a Looking Glass display
  slug: looking-glass-cast-hologram
  url: https://artifacts.apis.io/looking-glass/skills/looking-glass-cast-hologram.md
slug: looking-glass
tags:
- Company
- Holographic Displays
- Light Field
- 3D
- Developer Tools
- WebXR
- Hardware
- Holograms
- Media Player
website: https://lookingglassfactory.com
---
