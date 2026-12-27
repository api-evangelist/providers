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
    auth_clarity: bearer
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: PDF compression API for AI agents and developers.
  name: PDF Slim API
  slug: pdf-slim-api
- description: 'PDF Slim API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PDF Slim API
  slug: pdfslim-app-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/pdfslim-app/rules/pdfslim-app-rules.yml
  title: ''
  type: Spectral
  url: rules/pdfslim-app-rules.yml
- group: design
  href: https://artifacts.apis.io/pdfslim-app/vocabulary/pdfslim-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pdfslim-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pdfslim-app/conformance/pdfslim-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pdfslim-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/pdfslim-app/hosts/pdfslim-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfslim-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfslim-app/vendors/pdfslim-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfslim-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pdfslim-app/security/pdfslim-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfslim-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfslim.app/
- group: docs
  title: ''
  type: Documentation
  url: https://pdfslim.app/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.pdfslim.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfslim.app/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is publicly available despite API reference page.
  evidence:
  - status: 200
    url: https://api.pdfslim.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PDF Slim provides a free, browser‑based tool to compress PDF files to an exact target size without uploading them to any server. All processing happens locally in the user’s browser, ensuring privacy and speed. The service also offers an API (MCP and REST) for developers and AI agents to programmatically compress PDFs, with free tier limits and paid plans for larger files. Features include merging, splitting, converting to JPG, rotating, watermarking, protecting, adding page numbers, organizing, and cleaning metadata.
layout: provider
modified: '2026-11-20'
name: PDF Slim
nav: Providers
network: true
overview: 'PDF Slim is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Compression, Tool, and Open Source.


  The PDF Slim catalog on APIs.io includes 1 Spectral governance ruleset.


  PDF Slim''s developer surface includes documentation, API reference, pricing, and 7 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: PDF Slim API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: pdfslim-app-rules
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PDF Slim Domain Security
  slug: pdfslim-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pdfslim-app
tags:
- PDF
- Compression
- Tool
- Open Source
website: https://pdfslim.app/
---
