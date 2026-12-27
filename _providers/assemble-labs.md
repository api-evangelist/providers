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
- group: auth
  href: https://artifacts.apis.io/assemble-labs/security/assemble-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assemble-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assemblelabs.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/assemble-labs
- group: start
  title: ''
  type: SignUp
  url: https://calendly.com/assemble-labs/introduction
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assemblelabs
created: '2026-07-17'
description: Assemble Labs is an AI-powered hardware testing platform that autonomously designs and runs experiments on embedded systems, letting engineers validate firmware against specifications using real lab instruments without manual setup. It converts engineering requirements into executable test cases, drives physical devices through real instrument control (oscilloscopes, power profilers, logic analyzers from Saleae, Tektronix, Keysight, Rohde & Schwarz, Fluke, Yokogawa, National Instruments and Joulescope), performs root-cause analysis, proposes firmware fixes, and verifies them on actual hardware. Test results and reports are committed to Git for traceability. The product runs on-premises and air-gapped with zero data egress, and integrates with VS Code, Cursor, and Claude. Assemble Labs is an early-stage company (pre-seed, $1.3M led by Menlo Ventures) and is tracked in the API Evangelist network as a portfolio lead; it does not yet publish a public API, developer portal, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/assemble-labs.png
layout: provider
modified: '2026-07-18'
name: Assemble Labs
nav: Providers
network: true
overview: 'Assemble Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware Testing, Embedded Systems, Firmware, and Test Automation.


  Assemble Labs'' developer surface includes signup flow and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assemble-labs/assemble-labs-2026-07-25T201443.png
security:
- kind: domain-security
  name: Assemble Labs Domain Security
  slug: assemble-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: assemble-labs
tags:
- Company
- Hardware Testing
- Embedded Systems
- Firmware
- Test Automation
- Lab Automation
- Artificial Intelligence
website: https://assemblelabs.ai
---
