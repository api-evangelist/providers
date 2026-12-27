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
- group: other
  href: https://artifacts.apis.io/achira/hosts/achira-hosts.yml
  title: ''
  type: Hosts
  url: hosts/achira-hosts.yml
- group: other
  href: https://artifacts.apis.io/achira/vendors/achira-vendors.yml
  title: ''
  type: Vendors
  url: vendors/achira-vendors.yml
- group: auth
  href: https://artifacts.apis.io/achira/security/achira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/achira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://achira.ai
- group: company
  title: ''
  type: Careers
  url: https://achira.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://achira.ai/contact
coverage:
  checked: '2026-12-13'
  detail: achira.ai provides no API documentation or discoverable OpenAPI/GraphQL/AsyncAPI specs.
  evidence:
  - status: 200
    url: https://achira.ai
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Achira is a digital-biology company building molecular world models to transform drug discovery and the physical sciences. Founded by John Chodera, Theofanis Karaletsos, and Zavain Dar, it blends geometric deep learning, generative AI, physics, quantum chemistry, and statistical mechanics into foundation simulation models that enable out-of-distribution prediction at the atomistic scale — a "third path" between pure machine-learning approaches and traditional molecular dynamics simulation. Achira raised a $33M Series A from Dimension, Amplify Partners, NVIDIA NVentures, and Compound. As of this profile the company publishes no public developer API, documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/achira.png
layout: provider
modified: '2026-07-17'
name: Achira
nav: Providers
network: true
overview: Achira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Biology, Drug Discovery, Molecular Simulation, and Machine Learning.
random_paper: 16
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 12.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.32
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/achira/achira-2026-07-25T181455.png
security:
- kind: domain-security
  name: Achira Domain Security
  slug: achira-domain-security
  summary_line: TLSv1.3 · DMARC
slug: achira
tags:
- Company
- Digital Biology
- Drug Discovery
- Molecular Simulation
- Machine Learning
- Quantum Chemistry
- Computational Chemistry
- Artificial Intelligence
- Life Sciences
website: https://achira.ai
---
