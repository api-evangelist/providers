---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://usefulsensors.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.moonshine.ai/ — a different registrable domain (usefulsensors.com -> moonshine.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/useful-sensors/security/useful-sensors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useful-sensors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usefulsensors.com
- group: company
  title: ''
  type: Website
  url: https://moonshine.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.moonshine.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.moonshine.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/moonshine-ai/moonshine?tab=readme-ov-file#quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moonshine-ai
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/27qp9zSRXF
- group: build
  href: https://artifacts.apis.io/useful-sensors/packages/useful-sensors-packages.yml
  title: ''
  type: Packages
  url: packages/useful-sensors-packages.yml
- group: build
  href: https://artifacts.apis.io/useful-sensors/packages/useful-sensors-packages.yml
  title: ''
  type: SDKs
  url: packages/useful-sensors-packages.yml
- group: build
  href: https://artifacts.apis.io/useful-sensors/cli/useful-sensors-cli.yml
  title: ''
  type: CLI
  url: cli/useful-sensors-cli.yml
- group: operate
  href: https://artifacts.apis.io/useful-sensors/changelog/useful-sensors-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/useful-sensors-changelog.yml
- group: agent
  href: https://artifacts.apis.io/useful-sensors/llms/useful-sensors-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useful-sensors-llms.txt
created: '2026-07-17'
description: Useful Sensors, now operating as Moonshine AI, builds fast, low-resource, private-by-design AI that runs entirely on-device. Founded by former Google TensorFlow leads Pete Warden (CEO) and Manjunath Kudlur (CTO), the company started with plug-and-play hardware like the Person Sensor and Tiny Code Reader and now ships Moonshine, an MIT-licensed family of low-latency speech-to-text, text-to-speech, and intent-recognition models with SDKs for in-browser JavaScript, server-side Python, and C++ on edge devices. There is no hosted cloud API — all speech processing happens locally on the device.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/useful-sensors.png
layout: provider
modified: '2026-07-21'
name: Useful Sensors
nav: Providers
network: true
overview: 'Useful Sensors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Speech-to-Text, Text-to-Speech, and Voice.


  Useful Sensors'' developer surface includes documentation, getting-started guide, support, CLI, changelog, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/useful-sensors/useful-sensors-2026-09-02T165228.png
security:
- kind: domain-security
  name: Useful Sensors Domain Security
  slug: useful-sensors-domain-security
  summary_line: TLSv1.3 · DMARC
slug: useful-sensors
tags:
- Company
- Artificial Intelligence
- Speech-to-Text
- Text-to-Speech
- Voice
- Edge AI
- On-Device AI
- Machine Learning
- Open Source
website: https://usefulsensors.com
---
