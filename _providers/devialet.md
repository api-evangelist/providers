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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 5
  name: Devialet Agentic Access
  operation_count: 25
  slug: devialet-agentic-access
  summary_line: 25 operations · 18 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: http://192.168.1.20/ipcontrol/v1
  baseurl_source: declared
  description: Equalizer and night-mode settings, hosted by the system leader.
  name: Devialet Audio Settings API
  slug: devialet-audio-settings-api
- baseURL: http://192.168.1.20/ipcontrol/v1
  baseurl_source: declared
  description: Individual physical Devialet products on the local network, including accessories.
  name: Devialet Devices API
  slug: devialet-devices-api
- baseURL: http://192.168.1.20/ipcontrol/v1
  baseurl_source: declared
  description: Sets of one or more systems playing the same content in the multi-room configuration.
  name: Devialet Groups API
  slug: devialet-groups-api
- baseURL: http://192.168.1.20/ipcontrol/v1
  baseurl_source: declared
  description: Play, pause, mute, unmute, next, and previous on the group's current source.
  name: Devialet Playback API
  slug: devialet-playback-api
- baseURL: http://192.168.1.20/ipcontrol/v1
  baseurl_source: declared
  description: Volume query and control at the system level.
  name: Devialet Sound Control API
  slug: devialet-sound-control-api
- baseURL: http://192.168.1.20/ipcontrol/v1
  baseurl_source: declared
  description: Sets of one or more speakers that always share playback state (solo or stereo).
  name: Devialet Systems API
  slug: devialet-systems-api
artifact_total: 19
collections:
- collection_type: open
  name: Devialet IP Control Audio Settings API
  slug: open-devialet-audio-settings-api
- collection_type: open
  name: Devialet IP Control Devices API
  slug: open-devialet-devices-api
- collection_type: open
  name: Devialet IP Control Groups API
  slug: open-devialet-groups-api
- collection_type: open
  name: Devialet IP Control Playback API
  slug: open-devialet-playback-api
- collection_type: open
  name: Devialet IP Control Sound Control API
  slug: open-devialet-sound-control-api
- collection_type: open
  name: Devialet IP Control Systems API
  slug: open-devialet-systems-api
common:
- group: agent
  href: https://artifacts.apis.io/devialet/agentic-access/devialet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/devialet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/devialet/security/devialet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devialet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.devialet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.devialet.com/hc/en-us/articles/4415207423378-Phantom-s-documentation-for-piloting-them-via-IP
- group: docs
  href: https://artifacts.apis.io/devialet/openapi/_original/devialet-ip-control-r1.pdf
  title: ''
  type: APIReference
  url: openapi/_original/devialet-ip-control-r1.pdf
- group: operate
  title: ''
  type: Support
  url: https://help.devialet.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/devialet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.devialet.com/en-eu/legal/general-terms-of-sale/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.devialet.com/en-eu/legal/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.devialet.com/en-eu/legal/compliance/
- group: agent
  href: https://artifacts.apis.io/devialet/llms/devialet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devialet-llms.txt
- group: auth
  href: https://artifacts.apis.io/devialet/authentication/devialet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devialet-authentication.yml
- group: design
  href: https://artifacts.apis.io/devialet/errors/devialet-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/devialet-error-codes.yml
- group: design
  href: https://artifacts.apis.io/devialet/conventions/devialet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devialet-conventions.yml
- group: design
  href: https://artifacts.apis.io/devialet/conventions/devialet-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/devialet-conventions.yml
- group: design
  href: https://artifacts.apis.io/devialet/lifecycle/devialet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/devialet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/devialet/changelog/devialet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/devialet-changelog.yml
- group: design
  href: https://artifacts.apis.io/devialet/conformance/devialet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devialet-conformance.yml
- group: build
  href: https://artifacts.apis.io/devialet/packages/devialet-packages.yml
  title: ''
  type: Packages
  url: packages/devialet-packages.yml
- group: design
  href: https://artifacts.apis.io/devialet/data-model/devialet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/devialet-data-model.yml
- group: build
  href: https://artifacts.apis.io/devialet/examples/devialet-ip-control-examples.yml
  title: ''
  type: Examples
  url: examples/devialet-ip-control-examples.yml
- group: other
  href: https://artifacts.apis.io/devialet/overlays/devialet-ip-control-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/devialet-ip-control-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/devialet/mcp/devialet-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/devialet-mcp.yml
- group: build
  href: https://artifacts.apis.io/devialet/mcp/devialet-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/devialet-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/devialet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  title: ''
  type: HiiveListing
  url: https://www.hiive.com/securities/devialet-stock
- group: commercial
  href: https://artifacts.apis.io/devialet/terms/devialet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/devialet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/devialet/privacy/devialet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/devialet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/devialet/eligibility/devialet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/devialet-eligibility.yml
created: '2026-08-04'
description: Devialet is a French high-end audio company founded and headquartered in Paris, known for the Phantom active loudspeaker range, the Dione soundbar, the Mania portable speaker, the Gemini earbuds, and the Expert Pro amplifier line, and for patented acoustic technologies including ADH (Analog Digital Hybrid), SAM (Speaker Active Matching), and the EVO embedded platform. Its developer-facing surface is the Devialet IP Control API — an unauthenticated HTTP API served by the speakers themselves on the local network under the /ipcontrol/v1 path, introduced with DOS 2.14 firmware and documented by Devialet as a PDF reference for system integrators. It exposes device, system, and group state plus playback, volume, equalizer, night mode, Bluetooth pairing, and power and factory-reset commands, with mDNS/DNS-SD discovery. Devialet also ships certified home-automation drivers for Crestron and Control4 alongside the raw API.
image: https://assets.devialet.com//media/dvl_media/Visual_Devialet_Phantom_Ultimate_98_dB_Stereo_LP_16_9.png?twic=v1/cover=1.91:1/resize=1200x630
layout: provider
modified: '2026-08-04'
name: Devialet
nav: Providers
network: true
overview: 'Devialet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Audio Settings API, Devices API, Groups API, and 3 more. Tagged areas include Audio, Consumer Electronics, Smart Speakers, Home Automation, and Custom Installation.


  The Devialet catalog on APIs.io includes 1 Spectral governance ruleset.


  Devialet''s developer surface includes documentation, API reference, support, authentication, changelog, code examples, and 23 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Devialet API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: devialet-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 17.8
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/devialet/devialet-2026-08-07T164327.png
security:
- kind: authentication
  name: Devialet Authentication
  slug: devialet-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Devialet Domain Security
  slug: devialet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Control playback on a Devialet group
  slug: devialet-control-playback
  url: https://artifacts.apis.io/devialet/skills/devialet-control-playback.md
- name: Discover a Devialet installation
  slug: devialet-discover-installation
  url: https://artifacts.apis.io/devialet/skills/devialet-discover-installation.md
- name: Tune sound on a Devialet system
  slug: devialet-tune-sound
  url: https://artifacts.apis.io/devialet/skills/devialet-tune-sound.md
slug: devialet
tags:
- Audio
- Consumer Electronics
- Smart Speakers
- Home Automation
- Custom Installation
- Device Control
- Local Network API
- IoT
- Hardware
- Music
- France
website: https://www.devialet.com/
---
