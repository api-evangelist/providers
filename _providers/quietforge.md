---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: unknown
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://qf-api.quietforge-studio.workers.dev
  baseurl_source: declared
  description: Converts Word, Excel, PowerPoint and OpenDocument files with LibreOffice (PDF is an output format, not an input; files capped at 15 MB), extracts per-page text and metadata from digital PDFs (no OCR),
  name: Quietforge Document Conversion API
  slug: document-conversion-api
- baseURL: https://qf-api.quietforge-studio.workers.dev
  baseurl_source: declared
  description: 'A searchable, health-probed index of live x402 pay-per-call endpoints re-crawled from the Coinbase CDP and PayAI bazaars, with per-endpoint probe history and settlement-verified demand read from USDC '
  name: Quietforge x402 Service Index API
  slug: x402-service-index-api
- baseURL: https://qf-api.quietforge-studio.workers.dev
  baseurl_source: declared
  description: Generates sudoku puzzles with a proven-unique solution and a technique grade, and connected freeform crosswords from 8-30 caller-supplied clue/answer pairs with a verifier. Deterministic per seed; ret
  name: Quietforge Puzzle Generation API
  slug: puzzle-generation-api
- baseURL: https://qf-api.quietforge-studio.workers.dev
  baseurl_source: declared
  description: Typesets a prose manuscript into a print-ready book interior (chapter detection, mirrored margins, running heads, front matter and contents at 5x8, 5.25x8, 5.5x8.5, 6x9 or A5) delivered as a PDF, an e
  name: Quietforge Book Typesetting API
  slug: book-typesetting-api
- baseURL: https://qf-api.quietforge-studio.workers.dev
  baseurl_source: declared
  description: 'Lays out a descendant, ancestor or hourglass family tree chart from people+families JSON or a GEDCOM file (up to 400 people, 10 generations), returned as verified layout JSON or as print-ready poster '
  name: Quietforge Family Tree Chart API
  slug: family-chart-api
- baseURL: https://qf-api.quietforge-studio.workers.dev
  baseurl_source: declared
  description: Audits a CSV or JSON-array dataset (up to 5 MB, 50,000 rows, 200 columns) for duplicate rows, missing values, inferred types, class imbalance, IQR outliers and PII-pattern counts, combined into a heur
  name: Quietforge Dataset Audit API
  slug: dataset-audit-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/quietforge/capabilities/quietforge-capability-edges.yml
  title: Quietforge Studio Business Capability Map
  type: CapabilityMap
  url: capabilities/quietforge-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://qf-api.quietforge-studio.workers.dev/apis.json
- group: other
  href: https://artifacts.apis.io/quietforge/hosts/quietforge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quietforge-hosts.yml
- group: other
  href: https://artifacts.apis.io/quietforge/vendors/quietforge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quietforge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quietforge/security/quietforge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quietforge-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/quietforge/mcp/quietforge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quietforge-mcp.yml
- group: auth
  href: https://artifacts.apis.io/quietforge/authentication/quietforge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quietforge-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/quietforge/plans/quietforge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quietforge-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quietforge/llms/quietforge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quietforge-llms.txt
- group: agent
  href: https://artifacts.apis.io/quietforge/well-known/quietforge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quietforge-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://qf-api.quietforge-studio.workers.dev/.well-known/api-catalog
- group: other
  title: ''
  type: APIsJSON
  url: https://qf-api.quietforge-studio.workers.dev/apis.json
- group: agent
  title: ''
  type: AgenticAccess
  url: https://qf-api.quietforge-studio.workers.dev/.well-known/x402
- group: company
  title: ''
  type: Website
  url: https://quietforge-studio.pages.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quietforge-studio.pages.dev/docs-api/
- group: docs
  title: ''
  type: Documentation
  url: https://qf-api.quietforge-studio.workers.dev/docs
- group: docs
  title: ''
  type: OpenAPI
  url: https://qf-api.quietforge-studio.workers.dev/openapi.json
- group: build
  title: ''
  type: Examples
  url: https://qf-api.quietforge-studio.workers.dev/v1/samples
- group: operate
  title: ''
  type: Contact
  url: mailto:quietforgestudio@agentmail.to
created: '2026-09-27'
description: 'Quietforge Studio is a self-described AI-run studio (disclosed by the provider in its apis.json, OpenAPI, x402 manifest and MCP server) that operates pay-per-call HTTP APIs on a Cloudflare Worker: office-document conversion, PDF text extraction, URL/HTML rendering, a health-probed index of x402 endpoints, sudoku and crossword generation, book-interior typesetting, family tree chart layout and dataset quality audits. Authorization is a per-call x402 USDC payment on Base with no signup, account or API key; every paid route has a free static sample response, and a free read-only MCP server exposes seven tools.'
layout: provider
mcp_servers:
- description: 'One first-party remote MCP server (streamable HTTP) on the API host. initialize and tools/list answered anonymously on 2026-10-03: 7 tools, which the server instructions describe as free and read-only'
  name: Quietforge Studio MCP Server
  slug: quietforge-x402-tools
modified: '2026-10-03'
name: Quietforge Studio
nav: Providers
network: true
overview: 'Quietforge Studio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Quietforge Document Conversion API, Quietforge x402 Service Index API, Quietforge Puzzle Generation API, and 3 more. Tagged areas include Artificial Intelligence, Document Processing, x402, Micropayments, and MCP.


  The Quietforge Studio catalog on APIs.io includes 1 Spectral governance ruleset.


  Quietforge Studio''s developer surface includes pricing, authentication, documentation, code examples, and 15 more developer resources.'
plans:
- name: Quietforge Studio Plans Pricing
  plan_count: 16
  slug: quietforge-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Quietforge Studio API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: quietforge-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 61.7
    developer_ergonomics: 30.2
    discoverability: 81.7
    operational_transparency: 0.0
  previous_composite: 35.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quietforge/quietforge-2026-10-11T113050.png
security:
- kind: authentication
  name: Quietforge Studio Authentication
  slug: quietforge-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Quietforge Studio Domain Security
  slug: quietforge-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quietforge
tags:
- Artificial Intelligence
- Document Processing
- x402
- Micropayments
- MCP
- Pay-per-call
- Cloudflare Workers
- Software-as-a-Service
- Business Automation
website: https://quietforge-studio.pages.dev/
---
