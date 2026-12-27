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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: llmsmap.me Agentic Access
  operation_count: 3
  slug: llmsmap-me-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://llmsmap.me
  baseurl_source: declared
  description: Approved public catalog entries
  name: llmsmap.me Directory API
  slug: llmsmap-me-directory-api
- baseURL: https://llmsmap.me
  baseurl_source: declared
  description: Privacy-preserving submission status lookup
  name: llmsmap.me Submissions API
  slug: llmsmap-me-submissions-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/llmsmap-me/agentic-access/llmsmap-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llmsmap-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/llmsmap-me/rules/llmsmap-me-rules.yml
  title: ''
  type: Spectral
  url: rules/llmsmap-me-rules.yml
- group: design
  href: https://artifacts.apis.io/llmsmap-me/json-ld/llmsmap-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/llmsmap-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/llmsmap-me/vocabulary/llmsmap-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llmsmap-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/llmsmap-me/data-model/llmsmap-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/llmsmap-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/llmsmap-me/errors/llmsmap-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/llmsmap-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/llmsmap-me/conformance/llmsmap-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/llmsmap-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/llmsmap-me/llms/llmsmap-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llmsmap-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/llmsmap-me/mcp/llmsmap-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/llmsmap-me-mcp.yml
- group: other
  href: https://artifacts.apis.io/llmsmap-me/hosts/llmsmap-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llmsmap-me-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llmsmap.me/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llmsmap.me/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/llmsmap-me/security/llmsmap-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llmsmap-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llmsmap.me/
- group: docs
  title: ''
  type: Documentation
  url: https://llmsmap.me/api-docs/
- group: company
  title: ''
  type: Blog
  url: https://llmsmap.me/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://llmsmap.me/submit/
- group: operate
  title: ''
  type: Support
  url: https://llmsmap.me/contacts/
created: '2026-11-17'
description: llmsmap.me operates a global directory of websites that publish llms.txt and llms-full.txt files, facilitating AI agents to discover and interact with AI‑ready sites. The platform provides audit tools, standards information, a blog, and an API for accessing the directory data, aiming to improve AI search, readiness assessment, and crawler compatibility across the web.
image: https://llmsmap.me/opengraph-image/
json_schemas:
- name: CatalogResponse
  property_count: 4
  slug: llmsmap-me-catalog-response
- name: DirectoryResponse
  property_count: 1
  slug: llmsmap-me-directory-response
- name: SubmissionStatus
  property_count: 10
  slug: llmsmap-me-submission-status
jsonld:
- class_count: 8
  name: Llmsmap Me Context
  property_count: 41
  slug: llmsmap-me-context
layout: provider
mcp_servers:
- description: Remote MCP server at llmsmap.me.
  name: llmsmap.me MCP Server
  slug: llmsmap-me-mcp-yml
modified: '2026-11-17'
name: llmsmap.me
nav: Providers
network: true
overview: 'llmsmap.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Directory API and Submissions API. Tagged areas include Directory, AI Readiness, llms.txt, Llms Full.txt, and Generators.


  The llmsmap.me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  llmsmap.me''s developer surface includes documentation, engineering blog, getting-started guide, support, and 14 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: llmsmap.me API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: llmsmap-me-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 40.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/llmsmap-me/llmsmap-me-2026-12-08T225100.png
security:
- kind: domain-security
  name: llmsmap.me Domain Security
  slug: llmsmap-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: llmsmap-me
tags:
- Directory
- AI Readiness
- llms.txt
- Llms Full.txt
- Generators
- Crawlers
website: https://llmsmap.me/
---
