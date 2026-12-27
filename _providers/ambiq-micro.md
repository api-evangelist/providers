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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://ambiq.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://ambiq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ambiq.com/ai/sdk/
- group: docs
  title: ''
  type: Documentation
  url: https://ambiqai.github.io/neuralSPOT/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmbiqAI
- group: company
  title: ''
  type: Blog
  url: https://ambiq.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://ambiq.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ambiq.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ambiq.com/terms-and-conditions/
- group: build
  href: https://artifacts.apis.io/ambiq-micro/packages/ambiq-micro-packages.yml
  title: ''
  type: Packages
  url: packages/ambiq-micro-packages.yml
- group: build
  href: https://artifacts.apis.io/ambiq-micro/packages/ambiq-micro-packages.yml
  title: ''
  type: SDKs
  url: packages/ambiq-micro-packages.yml
- group: auth
  href: https://artifacts.apis.io/ambiq-micro/security/ambiq-micro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambiq-micro-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ambiq-micro/terms/ambiq-micro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ambiq-micro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ambiq-micro/privacy/ambiq-micro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ambiq-micro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ambiq-micro/eligibility/ambiq-micro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ambiq-micro-eligibility.yml
created: '2026-07-17'
description: Ambiq Micro is a semiconductor company that designs ultra-low-power System-on-Chip (SoC) solutions for battery-powered and endpoint-AI devices. Its proprietary Subthreshold Power Optimized Technology (SPOT) platform lets its Apollo family of Arm Cortex-M microcontrollers and Artasie real-time clocks run at extremely low energy, powering wearables, hearables, healthcare, smart-home, industrial and gaming devices. Ambiq's developer surface is an embedded C/C++ toolchain - the AmbiqSuite SDK and the open-source neuralSPOT AI SDK/Toolkit - plus a set of first-party Python AI toolkits (heartKIT, sleepKIT, physioKIT, neuralspotx) published on PyPI and GitHub (AmbiqAI, AmbiqMicro). This is not a web/REST API provider; it is profiled here for its open-source developer and AI SDK footprint.
image: https://ambiq.com/wp-content/uploads/2023/09/ambiq-visual.jpg
layout: provider
modified: '2026-10-06'
name: Ambiq Micro
nav: Providers
network: true
overview: 'Ambiq Micro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardtech, Semiconductors, Microcontrollers, and Edge AI.


  Ambiq Micro''s developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 18.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ambiq-micro/ambiq-micro-2026-07-25T200028.png
security:
- kind: domain-security
  name: Ambiq Micro Domain Security
  slug: ambiq-micro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ambiq-micro
tags:
- Company
- Hardtech
- Semiconductors
- Microcontrollers
- Edge AI
- Embedded
- Low Power
- SDK
- Wearables
- IoT
website: https://ambiq.com
---
