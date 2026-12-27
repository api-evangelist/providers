---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Smart OCR Agentic Access
  operation_count: 6
  slug: smartocr-dev-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.smartocr.dev
  baseurl_source: declared
  description: The Extract API from Smart OCR, for extract.
  name: Smart OCR Extract API
  slug: smartocr-dev-extract-api
- baseURL: https://api.smartocr.dev
  baseurl_source: declared
  description: The Extract Async API from Smart OCR, for extract async.
  name: Smart OCR Extract Async API
  slug: smartocr-dev-extract-async-api
- baseURL: https://api.smartocr.dev
  baseurl_source: declared
  description: The Extract Table API from Smart OCR, for extract table.
  name: Smart OCR Extract Table API
  slug: smartocr-dev-extract-table-api
- baseURL: https://api.smartocr.dev
  baseurl_source: declared
  description: The Job API from Smart OCR, for job.
  name: Smart OCR Job API
  slug: smartocr-dev-job-api
- baseURL: https://api.smartocr.dev
  baseurl_source: declared
  description: The Mcp API from Smart OCR, for mcp.
  name: Smart OCR MCP API
  slug: smartocr-dev-mcp-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/smartocr-dev/agentic-access/smartocr-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smartocr-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/smartocr-dev/rate-limits/smartocr-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smartocr-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smartocr-dev/plans/smartocr-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartocr-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smartocr-dev/rules/smartocr-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/smartocr-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/smartocr-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/smartocr-dev/cli/smartocr-dev-cli.yml
  title: ''
  type: CLI
  url: cli/smartocr-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/smartocr-dev/conventions/smartocr-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smartocr-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/smartocr-dev/lifecycle/smartocr-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smartocr-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smartocr-dev/errors/smartocr-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smartocr-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smartocr-dev/conformance/smartocr-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smartocr-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/smartocr-dev/overlays/smartocr-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smartocr-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/smartocr-dev/llms/smartocr-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smartocr-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/smartocr-dev/mcp/smartocr-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/smartocr-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/smartocr-dev/mcp/smartocr-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smartocr-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/smartocr-dev/well-known/smartocr-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smartocr-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/smartocr-dev/hosts/smartocr-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartocr-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/smartocr-dev/integrations/smartocr-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smartocr-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smartocr-dev/vendors/smartocr-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smartocr-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/smartocr-dev/packages/smartocr-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/smartocr-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/smartocr-dev/packages/smartocr-dev-packages.yml
  title: ''
  type: Packages
  url: packages/smartocr-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/smartocr-dev/authentication/smartocr-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smartocr-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smartocr-dev/security/smartocr-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartocr-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smartocr.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://smartocr.dev/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://smartocr.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://smartocr.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://smartocr.dev/#pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@smartocr.dev
- group: start
  title: ''
  type: SignUp
  url: https://app.smartocr.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smartocr.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smartocr.dev/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://smartocr.dev/refund-policy
- group: other
  title: ''
  type: WebApplication
  url: https://read.smartocr.dev/
created: '2026-12-24'
description: Smart OCR (smartocr.dev, also styled SmartOCR) is a multi-provider AI OCR and structured data extraction API that turns PDFs, scanned invoices, vendor bills, bank statements, receipts and images into custom-schema JSON or clean spreadsheet tables. It routes documents across OCR engines such as AWS Textract, offers a remote MCP server for AI assistants, an installable agent skill, and a no-code PDF to Excel/CSV web app (read.smartocr.dev), with pay-as-you-go per-page credit pricing and x-api-key authentication.
image: https://smartocr.dev/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.smartocr.dev over streamable HTTP requiring an API key; 7 tools listed.
  name: Smart OCR MCP Server
  slug: smartocr-mcp
modified: '2026-12-24'
name: Smart OCR
nav: Providers
network: true
overview: 'Smart OCR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Extract API, Extract Async API, Extract Table API, and 2 more. Tagged areas include Company, OCR, Document Extraction, Invoices, and Receipts.


  The Smart OCR catalog on APIs.io includes 1 Spectral governance ruleset.


  Smart OCR''s developer surface includes CLI, authentication, API reference, documentation, engineering blog, pricing, support, and 26 more developer resources.'
plans:
- name: Smart OCR Plans Pricing
  plan_count: 4
  slug: smartocr-dev-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Smart OCR Rate Limits
  slug: smartocr-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Smart OCR API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: smartocr-dev-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Smart OCR Authentication
  slug: smartocr-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Smart OCR Domain Security
  slug: smartocr-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: smartocr-dev-async-extraction
  slug: smartocr-dev-async-extraction
  url: https://artifacts.apis.io/smartocr-dev/skills/smartocr-dev-async-extraction.md
- name: smartocr-dev-extract-custom-json
  slug: smartocr-dev-extract-custom-json
  url: https://artifacts.apis.io/smartocr-dev/skills/smartocr-dev-extract-custom-json.md
- name: smartocr-dev-extract-table
  slug: smartocr-dev-extract-table
  url: https://artifacts.apis.io/smartocr-dev/skills/smartocr-dev-extract-table.md
- name: smartocr
  slug: smartocr-dev-provider-skill
  url: https://artifacts.apis.io/smartocr-dev/skills/smartocr-dev-provider-skill.md
slug: smartocr-dev
tags:
- Company
- OCR
- Document Extraction
- Invoices
- Receipts
- PDF
- JSON
- MCP
- Artificial Intelligence
website: https://smartocr.dev/
---
