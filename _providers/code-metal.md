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
  href: https://artifacts.apis.io/code-metal/security/code-metal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code-metal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codemetal.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CodeMetalAI
- group: company
  title: ''
  type: Blog
  url: https://www.codemetal.ai/news
- group: operate
  title: ''
  type: Support
  url: https://www.codemetal.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codemetal.ai/privacy
- group: other
  href: https://artifacts.apis.io/code-metal/privacy/code-metal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/code-metal-privacy-policy.yml
created: '2026-07-17'
description: Code Metal is a Boston-based AI company building a verifiable code translation and optimization platform for mission-critical, edge, and regulated industries including defense, automotive, semiconductor, robotics, and aerospace. The platform ingests high-level research and prototype code (Python, MATLAB, Julia) and produces optimized, edge-ready low-level code across C/C++, Rust, VHDL, Verilog, CUDA, HIP, and ONNX, using a divide-and-conquer pipeline that instruments and tests, translates and verifies functional equivalence, then optimizes and benchmarks against target CPU/GPU/FPGA runtimes. Code Metal was surfaced as a portfolio company of Accel and added to the API Evangelist network. As of this enrichment pass the company publishes no public API, developer documentation, or specification surface; this profile carries verified company identity plus a probed domain-security posture.
image: https://codemetal.ai/preview-image.png
layout: provider
modified: '2026-07-18'
name: Code Metal
nav: Providers
network: true
overview: 'Code Metal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Code Translation, Edge Computing, and Developer Tools.


  Code Metal''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.13
  coverage:
    artifact_dirs: 6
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/code-metal/code-metal-2026-07-25T205910.png
security:
- kind: domain-security
  name: Code Metal Domain Security
  slug: code-metal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: code-metal
tags:
- Company
- Artificial Intelligence
- Code Translation
- Edge Computing
- Developer Tools
- Compilers
- Defense
- Embedded
website: https://www.codemetal.ai/
---
