---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A flexible, powerful standard gRPC / Protocol Buffers API for neural interface devices. The SynapseDevice service exposes device discovery, info, configuration of on-device signal chains, start/stop, '
  name: Synapse Protocol
  slug: synapse-protocol
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://science.xyz/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://science.xyz/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://science.xyz/legal/privacy
- group: company
  title: ''
  type: Website
  url: https://science.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://science.xyz/docs/d/synapse/index
- group: docs
  title: ''
  type: Documentation
  url: https://science.xyz/docs/d/synapse/index
- group: start
  title: ''
  type: GettingStarted
  url: https://science.xyz/docs/d/synapse/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://science.xyz/docs/d/synapse/changelog
- group: operate
  title: ''
  type: Support
  url: https://science.xyz/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sciencecorp
- group: auth
  href: https://artifacts.apis.io/science-corporation/security/science-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/science-corporation-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/science-corporation/terms/science-corporation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/science-corporation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/science-corporation/eligibility/science-corporation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/science-corporation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/science-corporation/ai-preferences/science-corporation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/science-corporation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/science-corporation/data-license/science-corporation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/science-corporation-data-license.yml
created: '2026-07-17'
description: Science Corporation is a neurotechnology company founded in 2021 by former Neuralink president Max Hodak, developing brain-computer interfaces and implantable neural devices to restore vision, cognition, and mobility (its PRIMA retinal implant and biohybrid BCI are its marquee programs). Its developer-facing surface is the Synapse Protocol, a flexible gRPC / Protocol Buffers standard API — paired with the Neural Data Transport Protocol (NDTP) — for discovering neural interface devices on a local network, configuring on-device signal chains (broadband source, spike detector, electrical/optical stimulation, disk writer, camera nodes), and streaming high-throughput neural data over UDP. Official client libraries ship for Python (science-synapse, including the synapsectl CLI), TypeScript, and C++, all generated from the open protobuf definitions in the sciencecorp GitHub org.
image: https://science.xyz/favicon.ico
layout: provider
modified: '2026-07-21'
name: Science Corporation
nav: Providers
network: true
overview: 'Science Corporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neurotechnology, Brain-Computer Interface, Neural Interface, and Medical Devices.


  Science Corporation''s developer surface includes engineering blog, documentation, getting-started guide, changelog, support, and 10 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 35.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 35.5
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/science-corporation/science-corporation-2026-09-02T154534.png
security:
- kind: domain-security
  name: Science Corporation Domain Security
  slug: science-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Record neural data from a Synapse device
  slug: science-corporation-record-neural-data
  url: https://artifacts.apis.io/science-corporation/skills/science-corporation-record-neural-data.md
slug: science-corporation
tags:
- Company
- Neurotechnology
- Brain-Computer Interface
- Neural Interface
- Medical Devices
- gRPC
- Protocol Buffers
- Streaming
- Neuroscience
- Bioelectronics
website: https://science.xyz
---
