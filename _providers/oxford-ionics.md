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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: IonQ
  type: ParentCompany
  url: https://apis.io/providers/ionq/
- group: company
  title: ''
  type: Website
  url: https://oxionics.com
- group: company
  title: ''
  type: Blog
  url: https://www.oxionics.com/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oxionics.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.oxionics.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/oxford-ionics/security/oxford-ionics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxford-ionics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/oxford-ionics/privacy/oxford-ionics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oxford-ionics-privacy-policy.yml
created: '2026-07-17'
description: Oxford Ionics is a quantum computing hardware company founded in Oxford, UK that designs and builds trapped-ion quantum computers powered by its proprietary Electronic Qubit Control (EQC) technology, which uses integrated semiconductor chips rather than lasers to control qubits. The company holds published records across single-qubit gate fidelity, two-qubit gate fidelity, and state preparation/measurement, and builds compact, field-upgradeable, data-center-ready QPUs that fit standard server racks and integrate with AWS and NVIDIA stacks. Its roadmap targets 16-64 qubits (2025), 256+ qubits (2026), and 10,000+ qubits (2027). Oxford Ionics was acquired by IonQ in 2025. As of this profile the company publishes no public developer API, SDKs, MCP server, or API documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oxford-ionics.png
layout: provider
modified: '2026-07-20'
name: Oxford Ionics
nav: Providers
network: true
overview: 'Oxford Ionics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Quantum Computing, Quantum, and Hardware.


  Oxford Ionics'' developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oxford-ionics/oxford-ionics-2026-08-07T191205.png
security:
- kind: domain-security
  name: Oxford Ionics Domain Security
  slug: oxford-ionics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oxford-ionics
tags:
- Company
- Frontier Tech
- Quantum Computing
- Quantum
- Hardware
- Trapped Ion
- Semiconductors
- Deep Tech
website: https://oxionics.com
---
