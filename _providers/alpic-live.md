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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: In-process library API for acquiring and analyzing EEG/EMG/ECG/PPG and other biosensor data from more than 30 supported boards (OpenBCI, Muse, Neurosity, Unicorn, BrainBit, Mentalab, EmotiBit, PiEEG a
  name: BrainFlow Biosensor Library API
  slug: brainflow-biosensor-library-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/alpic-live/changelog/alpic-live-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alpic-live-changelog.yml
- group: operate
  href: https://artifacts.apis.io/alpic-live/lifecycle/alpic-live-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alpic-live-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alpic-live/lifecycle/alpic-live-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alpic-live-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/alpic-live/hosts/alpic-live-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alpic-live-hosts.yml
- group: other
  href: https://artifacts.apis.io/alpic-live/vendors/alpic-live-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alpic-live-vendors.yml
- group: build
  href: https://artifacts.apis.io/alpic-live/packages/alpic-live-packages.yml
  title: ''
  type: SDKs
  url: packages/alpic-live-packages.yml
- group: build
  href: https://artifacts.apis.io/alpic-live/packages/alpic-live-packages.yml
  title: ''
  type: Packages
  url: packages/alpic-live-packages.yml
- group: auth
  href: https://artifacts.apis.io/alpic-live/security/alpic-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpic-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brainflow.org/
- group: docs
  title: ''
  type: Documentation
  url: https://brainflow.readthedocs.io/en/stable/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brainflow-dev/brainflow
- group: company
  title: ''
  type: Blog
  url: https://brainflow.org/blog
- group: operate
  title: ''
  type: Support
  url: https://brainflow.org/contact
- group: operate
  title: ''
  type: Roadmap
  url: https://brainflow.org/roadmap
- group: start
  title: ''
  type: GettingStarted
  url: https://brainflow.org/get_started
coverage:
  checked: '2026-12-25'
  detail: BrainFlow is a biosignal LIBRARY (C++ core with Python/Java/C#/R/MATLAB/Julia/TypeScript/Rust/Swift bindings distributed via PyPI/NuGet/Maven/CRAN), not a web API — it has no HTTP server, no api.brainflow.org (DNS does not resolve), and its public reference on brainflow.readthedocs.io documents library classes (BoardShim, DataFilter, MLModel) rather than HTTP operations, so no OpenAPI/AsyncAPI/GraphQL/gRPC/WSDL contract is published on the site, the docs host, or the brainflow-dev GitHub org. (This record was also the subject of an identity correction on 2026-12-24 — the harvest slug alpic-live came from an mcp-registry URL for an unrelated MCP hosting company; the Website pointer was redirected to brainflow.org and identity verified by exact name match.)
  evidence:
  - status: 404
    url: https://brainflow.org/openapi.json
  - status: 404
    url: https://brainflow.org/apis.json
  - status: 404
    url: https://brainflow.org/llms.txt
  - note: DNS does not resolve (no api subdomain)
    status: 0
    url: https://api.brainflow.org/
  - note: library class reference (BoardShim/DataFilter/MLModel) across language bindings; no HTTP methods or paths documented
    status: 200
    url: https://brainflow.readthedocs.io/en/stable/UserAPI.html
  - note: MCP registry only lists a third-party server (io.github.K-Dense-AI/labmcp-brainflow) that wraps the BrainFlow library; BrainFlow itself ships no MCP server
    status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=brainflow
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: BrainFlow is an open-source library for obtaining, parsing and analyzing EEG, EMG, ECG, PPG and other biosensor signals. It provides a uniform API across many biosensing boards (including OpenBCI, Muse, Neurosity, Unicorn and BrainBit), with language bindings for Python, C++, Java, C#, Julia, MATLAB, R, TypeScript and Rust, along with signal-processing and machine-learning helpers for working with raw biosensor data.
image: https://brainflow.org/img/brainflow_logo.png
layout: provider
modified: '2026-12-25'
name: BrainFlow
nav: Providers
network: true
overview: 'BrainFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biosensors, EEG, EMG, ECG, and Signal Processing.


  BrainFlow''s developer surface includes changelog, documentation, engineering blog, support, getting-started guide, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 31.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BrainFlow Domain Security
  slug: alpic-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alpic-live
tags:
- Biosensors
- EEG
- EMG
- ECG
- Signal Processing
- Brain-Computer Interface
- Open Source
- Scientific Computing
website: https://brainflow.org/
---
