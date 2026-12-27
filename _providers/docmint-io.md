---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Docmint Agentic Access
  operation_count: 1
  slug: docmint-io-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Remote MCP connector (https://docmint.io/api/mcp) whose tools find the right Docmint tool and return a preset link, plus the local stdio server docmint-mcp (npx -y docmint-mcp) that runs Docmint's PDF
  name: Docmint MCP
  slug: docmint-mcp
- baseURL: https://docmint.io
  baseurl_source: declared
  description: The Agent API from Docmint, for agent.
  name: Docmint Agent API
  slug: docmint-io-agent-api
artifact_total: 11
common:
- group: auth
  title: ''
  type: Security
  url: https://docmint.io/tools/security
- group: agent
  href: https://artifacts.apis.io/docmint-io/agentic-access/docmint-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docmint-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/docmint-io/rate-limits/docmint-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docmint-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/docmint-io/plans/docmint-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docmint-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docmint-io/rules/docmint-io-rules.yml
  title: ''
  type: Spectral
  url: rules/docmint-io-rules.yml
- group: design
  href: https://artifacts.apis.io/docmint-io/json-ld/docmint-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docmint-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/docmint-io/vocabulary/docmint-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docmint-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docmint-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docmint-io/data-model/docmint-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docmint-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/docmint-io/conventions/docmint-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/docmint-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/docmint-io/errors/docmint-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docmint-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docmint-io/conformance/docmint-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docmint-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docmint-io/llms/docmint-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docmint-io-llms.txt
- group: build
  href: https://artifacts.apis.io/docmint-io/mcp/docmint-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/docmint-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/docmint-io/mcp/docmint-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docmint-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/docmint-io/hosts/docmint-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docmint-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/docmint-io/vendors/docmint-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/docmint-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/docmint-io/packages/docmint-io-packages.yml
  title: ''
  type: SDKs
  url: packages/docmint-io-packages.yml
- group: build
  href: https://artifacts.apis.io/docmint-io/packages/docmint-io-packages.yml
  title: ''
  type: Packages
  url: packages/docmint-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docmint.io/llms.txt
- group: company
  title: ''
  type: Website
  url: https://docmint.io/
- group: auth
  href: https://artifacts.apis.io/docmint-io/security/docmint-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docmint-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docmint.io/ai
- group: company
  title: ''
  type: Blog
  url: https://docmint.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docmint.io/pricing
- group: start
  title: ''
  type: Login
  url: https://docmint.io/login
- group: start
  title: ''
  type: SignUp
  url: https://docmint.io/signup
- group: operate
  title: ''
  type: Support
  url: https://docmint.io/contact
- group: company
  title: ''
  type: About
  url: https://docmint.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docmint.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docmint.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docmint.io/privacy
created: '2026-12-24'
description: Docmint is a browser-based PDF and image toolkit that compresses, merges, splits, converts, signs, redacts, OCRs, protects and inspects files entirely on the user's own device with no uploads. For agents it publishes an unauthenticated link-builder HTTP API (GET /api/agent/link, described in OpenAPI 3.1) that returns a preset tool URL, a remote MCP connector at docmint.io/api/mcp for Claude.ai and ChatGPT, a local stdio MCP server (docmint-mcp on npm) that runs the tools on the user's machine, plus llms.txt and tools.json. Free with a daily run allowance; Pro and Business plans are unlimited.
image: https://docmint.io/opengraph-image
json_schemas:
- name: ToolLink
  property_count: 9
  slug: docmint-io-tool-link
jsonld:
- class_count: 2
  name: Docmint Io Context
  property_count: 11
  slug: docmint-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docmint.io.
  name: Docmint MCP server
  slug: docmint-mcp-server
modified: '2026-12-25'
name: Docmint
nav: Providers
network: true
overview: 'Docmint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent API, and 1 more. Tagged areas include Company, PDF, Documents, Document Processing, and MCP.


  The Docmint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Docmint''s developer surface includes API reference, documentation, engineering blog, pricing, signup flow, support, and 26 more developer resources.'
plans:
- name: Docmint Plans Pricing
  plan_count: 3
  slug: docmint-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Docmint Rate Limits
  slug: docmint-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Docmint API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: docmint-io-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Docmint Domain Security
  slug: docmint-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: docmint-get-tool-link
  slug: docmint-io-get-tool-link
  url: https://artifacts.apis.io/docmint-io/skills/docmint-io-get-tool-link.md
slug: docmint-io
tags:
- Company
- PDF
- Documents
- Document Processing
- MCP
- Privacy
- Image Processing
- AI Agents
website: https://docmint.io/
---
