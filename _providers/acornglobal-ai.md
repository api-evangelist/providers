---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ACORN GLOBAL Agentic Access
  operation_count: 5
  slug: acornglobal-ai-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Public remote Model Context Protocol server (acorn-global-public-discovery) exposing read-only tools to search and compare ACORN GLOBAL offers, read buyer guides and commercial boundaries, return free
  name: ACORN GLOBAL Public Discovery MCP Server
  slug: public-mcp-server
- baseURL: https://acornglobal.ai
  baseurl_source: declared
  description: The Public discovery API from ACORN GLOBAL, for public discovery.
  name: ACORN GLOBAL Public discovery API
  slug: acornglobal-ai-public-discovery-api
- baseURL: https://acornglobal.ai
  baseurl_source: declared
  description: The Public integration API from ACORN GLOBAL, for public integration.
  name: ACORN GLOBAL Public integration API
  slug: acornglobal-ai-public-integration-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/acornglobal-ai/agentic-access/acornglobal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acornglobal-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/acornglobal-ai/plans/acornglobal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acornglobal-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/acornglobal-ai/rules/acornglobal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/acornglobal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/acornglobal-ai/json-ld/acornglobal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acornglobal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/acornglobal-ai/vocabulary/acornglobal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acornglobal-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acornglobal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acornglobal-ai/data-model/acornglobal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acornglobal-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/acornglobal-ai/conventions/acornglobal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acornglobal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/acornglobal-ai/errors/acornglobal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acornglobal-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acornglobal-ai/conformance/acornglobal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acornglobal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acornglobal-ai/llms/acornglobal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acornglobal-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/acornglobal-ai/mcp/acornglobal-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/acornglobal-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/acornglobal-ai/mcp/acornglobal-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acornglobal-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/acornglobal-ai/hosts/acornglobal-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/acornglobal-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/acornglobal-ai/integrations/acornglobal-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/acornglobal-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/acornglobal-ai/vendors/acornglobal-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/acornglobal-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/acornglobal-ai/security/acornglobal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acornglobal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acornglobal.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://acornglobal.ai/dev
- group: docs
  title: ''
  type: APIReference
  url: https://acornglobal.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://acornglobal.ai/services
- group: operate
  title: ''
  type: Support
  url: https://acornglobal.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Acorn-Global
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acornglobal.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acornglobal.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://acornglobal.ai/confidentialite
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://acornglobal.ai/confidentialite
created: '2026-12-24'
description: ACORN GLOBAL is a Canadian-founded company (the trade name of Carl Laliberté, operating as a sole proprietorship in Delson, Québec) developing supervised agentic AI solutions under the ACORN ONE offering. It publishes a public, read-only service catalogue API described by an OpenAPI 3.1 document and a public remote MCP server, both on acornglobal.ai, that let agents discover its professional services, fixed-price digital kits and quote-only offers, and hand a human the existing Stripe-hosted checkout or free enquiry link; neither surface creates orders, payments or accounts.
image: https://acornglobal.ai/_cdn/static/b4be61c4-39c1-4b73-b955-6a095811839b-ACORN_OFFICIAL_SHARE_20261112.jpg?v=20261112
json_schemas:
- name: PublicCatalogue
  property_count: 16
  slug: acornglobal-ai-public-catalogue
jsonld:
- class_count: 2
  name: Acornglobal Ai Context
  property_count: 23
  slug: acornglobal-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at acornglobal.ai over streamable HTTP; 12 tools listed.
  name: ACORN GLOBAL MCP Server
  slug: acorn-global-public-discovery
modified: '2026-12-24'
name: ACORN GLOBAL
nav: Providers
network: true
overview: 'ACORN GLOBAL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Public discovery API, Public integration API, and 1 more. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Consulting.


  The ACORN GLOBAL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ACORN GLOBAL''s developer surface includes API reference, pricing, support, and 24 more developer resources.'
plans:
- name: ACORN GLOBAL Plans Pricing
  plan_count: 7
  slug: acornglobal-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: ACORN GLOBAL Rate Limits
  slug: acornglobal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ACORN GLOBAL API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: acornglobal-ai-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 42.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ACORN GLOBAL Domain Security
  slug: acornglobal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: embed-acorn-hosted-catalogue
  slug: acornglobal-ai-embed-hosted-catalogue
  url: https://artifacts.apis.io/acornglobal-ai/skills/acornglobal-ai-embed-hosted-catalogue.md
- name: find-and-compare-acorn-offers
  slug: acornglobal-ai-find-and-compare-offers
  url: https://artifacts.apis.io/acornglobal-ai/skills/acornglobal-ai-find-and-compare-offers.md
slug: acornglobal-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Consulting
- Catalog
- Automation
- Canada
website: https://acornglobal.ai/
---
