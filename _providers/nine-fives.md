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
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: http://192.168.0.95
  baseurl_source: declared
  description: Attenuation setpoint control
  name: Nine Fives Attenuator API
  slug: nine-fives-attenuator-api
- baseURL: http://192.168.0.95
  baseurl_source: declared
  description: Firmware status and dual-slot (A/B) updates
  name: Nine Fives Firmware API
  slug: nine-fives-firmware-api
- baseURL: http://192.168.0.95
  baseurl_source: declared
  description: Ethernet and USB-C interface configuration
  name: Nine Fives Network API
  slug: nine-fives-network-api
- baseURL: http://192.168.0.95
  baseurl_source: declared
  description: SPDT switch state control
  name: Nine Fives Switch API
  slug: nine-fives-switch-api
- baseURL: http://192.168.0.95
  baseurl_source: declared
  description: Device status and reboot
  name: Nine Fives System API
  slug: nine-fives-system-api
artifact_total: 15
collections:
- collection_type: open
  name: Nine Fives Programmable REST Attenuator API
  slug: open-nine-fives-attenuator-api
- collection_type: open
  name: Nine Fives Programmable REST Attenuator Firmware API
  slug: open-nine-fives-firmware-api
- collection_type: open
  name: Nine Fives Programmable REST Attenuator Network API
  slug: open-nine-fives-network-api
- collection_type: open
  name: Nine Fives Programmable REST Attenuator Switch API
  slug: open-nine-fives-switch-api
- collection_type: open
  name: Nine Fives Programmable REST Attenuator System API
  slug: open-nine-fives-system-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.ninefives.com/rss.xml
- group: other
  href: https://artifacts.apis.io/nine-fives/overlays/nine-fives-attenuator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nine-fives-attenuator-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nine-fives/security/nine-fives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nine-fives-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ninefives.com/pages/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ninefives.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ninefives.com/attenuator/rest-api/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ninefives.com/attenuator/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://blog.ninefives.com/
- group: operate
  title: ''
  type: Support
  url: https://ninefives.com/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://ninefives.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ninefives.com/policies/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://ninefives.com
- group: auth
  href: https://artifacts.apis.io/nine-fives/authentication/nine-fives-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nine-fives-authentication.yml
- group: design
  href: https://artifacts.apis.io/nine-fives/conventions/nine-fives-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nine-fives-conventions.yml
- group: design
  href: https://artifacts.apis.io/nine-fives/errors/nine-fives-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nine-fives-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nine-fives/lifecycle/nine-fives-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nine-fives-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nine-fives/conformance/nine-fives-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nine-fives-conformance.yml
- group: design
  href: https://artifacts.apis.io/nine-fives/data-model/nine-fives-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nine-fives-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nine-fives/well-known/nine-fives-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nine-fives-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nine-fives/llms/nine-fives-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nine-fives-llms.txt
- group: agent
  href: https://artifacts.apis.io/nine-fives/mcp/nine-fives-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nine-fives-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nine-fives/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/nine-fives/privacy/nine-fives-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nine-fives-privacy-policy.yml
created: '2026-07-17'
description: 'Nine Fives builds modern, simple-to-use RF (radio frequency) test equipment for next-generation spacecraft, drones, and cellphones. Founded in 2025 by Andrew Kurtz and Noah Levy — RF hardware engineers who spent a decade at SpaceX designing radios and test systems for Falcon 9, Dragon, and Starship — the Y Combinator-backed company sells programmable, network-connected instruments: the POE-ATTEN-6G programmable attenuator and the POE-SWITCH-6G programmable SPDT switch, powered over USB-C or Power over Ethernet. Each instrument is automation-first: it serves a JSON REST API and a SCPI command interface (raw TCP and HiSLIP/IVI-6.1) directly on the device, plus a browser Web UI and touchscreen, with no drivers to install — control it with a plain curl command. The NineVue platform adds version-controlled test-rack configuration and an LLM skill that turns a rack drawing into functional test-automation code.'
image: https://ninefives.com/cdn/shop/files/NineFivesLogo.svg?v=1775235707
layout: provider
modified: '2026-10-06'
name: Nine Fives
nav: Providers
network: true
overview: 'Nine Fives is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Attenuator API, Firmware API, Network API, and 2 more. Tagged areas include Company, RF Test Equipment, Test and Measurement, Hardware, and IoT.


  The Nine Fives catalog on APIs.io includes 1 Spectral governance ruleset.


  Nine Fives'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Nine Fives API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: nine-fives-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.96
  coverage:
    artifact_dirs: 23
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 14.0
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 0.0
  previous_composite: 31.0
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nine-fives/nine-fives-2026-08-07T185318.png
security:
- kind: authentication
  name: Nine Fives Authentication
  slug: nine-fives-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Nine Fives Domain Security
  slug: nine-fives-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Set RF attenuation on a Nine Fives attenuator
  slug: nine-fives-set-attenuation
  url: https://artifacts.apis.io/nine-fives/skills/nine-fives-set-attenuation.md
- name: Switch the RF path on a Nine Fives SPDT switch
  slug: nine-fives-switch-rf-path
  url: https://artifacts.apis.io/nine-fives/skills/nine-fives-switch-rf-path.md
slug: nine-fives
tags:
- Company
- RF Test Equipment
- Test and Measurement
- Hardware
- IoT
- Instrumentation
- Automation
- Aerospace
- Attenuator
- RF Switch
- SCPI
website: https://ninefives.com
---
