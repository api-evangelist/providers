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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Mzizi Agentic Access
  operation_count: 36
  slug: mzizi-dev-agentic-access
  summary_line: 36 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.mzizi.dev/v1
  baseurl_source: declared
  description: Ecosystem architecture, data layer, pipeline, sovereignty, the DNA-helix frontend model
  name: Mzizi Architecture API
  slug: mzizi-dev-architecture-api
- baseURL: https://api.mzizi.dev/v1
  baseurl_source: declared
  description: 'The Mzizi brand system: 21 colour families (7 minerals, 7 heritage tones, 7 experimental tones), each with its `-text` values, plus typography, spacing and the ecosystem brands'
  name: Mzizi Brand API
  slug: mzizi-dev-brand-api
- baseURL: https://api.mzizi.dev/v1
  baseurl_source: declared
  description: Documentation pages, changelog, AI instructions
  name: Mzizi Content API
  slug: mzizi-dev-content-api
- baseURL: https://api.mzizi.dev/v1
  baseurl_source: declared
  description: API metadata, health, search, stats
  name: Mzizi Discovery API
  slug: mzizi-dev-discovery-api
- baseURL: https://api.mzizi.dev/v1
  baseurl_source: declared
  description: Model Context Protocol server for AI assistants
  name: Mzizi MCP API
  slug: mzizi-dev-mcp-api
- baseURL: https://api.mzizi.dev/v1
  baseurl_source: declared
  description: Component registry (shadcn-compatible)
  name: Mzizi Registry API
  slug: mzizi-dev-registry-api
- baseURL: https://api.mzizi.dev/v1
  baseurl_source: declared
  description: Ubuntu doctrine — Five Pillars and Five Principles
  name: Mzizi Ubuntu API
  slug: mzizi-dev-ubuntu-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/mzizi-dev/agentic-access/mzizi-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mzizi-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mzizi-dev/rules/mzizi-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mzizi-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mzizi-dev/json-ld/mzizi-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mzizi-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mzizi-dev/vocabulary/mzizi-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mzizi-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mzizi-dev/data-model/mzizi-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mzizi-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/mzizi-dev/cli/mzizi-dev-cli.yml
  title: ''
  type: CLI
  url: cli/mzizi-dev-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/mzizi-dev/mzizi-site/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/mzizi-dev/errors/mzizi-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mzizi-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mzizi-dev/conformance/mzizi-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mzizi-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mzizi-dev/llms/mzizi-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mzizi-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mzizi-dev/a2a/mzizi-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mzizi-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mzizi-dev/mcp/mzizi-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mzizi-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mzizi-dev/well-known/mzizi-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mzizi-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/mzizi-dev/well-known/mzizi-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mzizi-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mzizi-dev/well-known/mzizi-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mzizi-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mzizi-dev/hosts/mzizi-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mzizi-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mzizi-dev/vendors/mzizi-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mzizi-dev-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.mzizi.dev/status
- group: start
  title: ''
  type: Sandbox
  url: https://mzizi.dev/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/mzizi-dev/mzizi/releases/tag/v0.9.0
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mzizi.dev/
- group: auth
  href: https://artifacts.apis.io/mzizi-dev/security/mzizi-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mzizi-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mzizi-dev/security/mzizi-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mzizi-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mzizi.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.mzizi.dev/v1/ui
- group: start
  title: ''
  type: GettingStarted
  url: https://mzizi.dev/language
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mzizi-dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mzizi.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mzizi.dev/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/mzizi-dev/workspace
created: '2026-11-19'
description: Mzizi is a general‑purpose programming language project aimed at improving the Rust developer experience by removing the need for borrows, lifetimes and ownership in user code. It provides a CLI, component library, and a compiler that translates Mzizi code into Rust, enabling rapid UI component development and future backend capabilities. The project is open‑source, currently in a research prototype phase, with benchmarks and tooling publicly available.
image: https://mzizi.dev/og/index.png
json_schemas:
- name: ApiDiscovery
  property_count: 9
  slug: mzizi-dev-api-discovery
- name: BrandSystem
  property_count: 20
  slug: mzizi-dev-brand-system
- name: ChangelogEntry
  property_count: 27
  slug: mzizi-dev-changelog-entry
- name: DataLayerArchitecture
  property_count: 6
  slug: mzizi-dev-data-layer-architecture
- name: RegistryItem
  property_count: 7
  slug: mzizi-dev-registry-item
- name: SovereigntyReport
  property_count: 5
  slug: mzizi-dev-sovereignty-report
jsonld:
- class_count: 41
  name: Mzizi Dev Context
  property_count: 144
  slug: mzizi-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mzizi.dev.
  name: Mzizi MCP Server
  slug: mzizi-dev-mcp-yml
modified: '2026-11-19'
name: Mzizi
nav: Providers
network: true
overview: 'Mzizi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Architecture API, Brand API, Content API, and 4 more. Tagged areas include Programming Language, Open Source, Rust, Compilers, and UI Components.


  The Mzizi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mzizi''s developer surface includes CLI, sandbox, changelog, documentation, API reference, getting-started guide, and 24 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Mzizi API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 6
    warn: 6
  slug: mzizi-dev-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Mzizi Domain Security
  slug: mzizi-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mzizi Vulnerability Disclosure
  slug: mzizi-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mzizi-dev
tags:
- Programming Language
- Open Source
- Rust
- Compilers
- UI Components
website: https://mzizi.dev/
---
