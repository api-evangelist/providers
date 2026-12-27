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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Python API and CLI for uniwire, providing validation, checking and rendering of electrical installation documents.
  name: uniwire API
  slug: uniwire-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/uniwire-sh/llms/uniwire-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniwire-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/uniwire-sh/mcp/uniwire-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uniwire-sh-mcp.yml
- group: other
  href: https://artifacts.apis.io/uniwire-sh/hosts/uniwire-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uniwire-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/uniwire-sh/vendors/uniwire-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uniwire-sh-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://uniwire.sh/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/uniwire-sh/security/uniwire-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniwire-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uniwire.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://uniwire.sh/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://uniwire.sh/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://uniwire.sh/docs/
- group: operate
  title: ''
  type: Support
  url: https://uniwire.sh/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uniwire.sh/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uniwire.sh/terms.html
coverage:
  checked: '2026-11-27'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://uniwire.sh/docs/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Uniwire provides an open standard for describing electrical installations as code. It offers JSON and Python schemas to model sources, protective devices, cables, and loads, enabling tools to generate compliance checks, bills of materials, and wire lists. The platform includes a viewer, documentation, and a CLI for installing the package via pip. Uniwire aims to make electrical diagrams version‑controlled, diffable, and reusable across projects.
image: https://uniwire.sh/assets/brand/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.uniwire.sh.
  name: uniwire MCP Server
  slug: uniwire-sh-mcp-yml
modified: '2026-11-27'
name: uniwire
nav: Providers
network: true
overview: 'uniwire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Electrical diagrams, Open Standard, JSON Schema, Python Library, and Viewer.


  uniwire''s developer surface includes changelog, documentation, API reference, getting-started guide, support, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uniwire Domain Security
  slug: uniwire-sh-domain-security
  summary_line: TLSv1.3 · HSTS
slug: uniwire-sh
tags:
- Electrical diagrams
- Open Standard
- JSON Schema
- Python Library
- Viewer
- Compliance Checks
- Bill of Materials
website: https://uniwire.sh/
---
