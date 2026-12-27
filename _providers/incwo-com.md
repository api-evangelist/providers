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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Incwo API provides access to its SaaS platform resources such as invoicing, CRM, and accounting data.
  name: Incwo API
  slug: incwo-api
- description: 'Incwo API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Incwo API
  slug: incwo-com-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/incwo-com/rules/incwo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/incwo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/incwo-com/json-ld/incwo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/incwo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/incwo-com/vocabulary/incwo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/incwo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/incwo-com/data-model/incwo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/incwo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/incwo-com/conformance/incwo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incwo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/incwo-com/llms/incwo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incwo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/incwo-com/mcp/incwo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/incwo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/incwo-com/hosts/incwo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incwo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/incwo-com/vendors/incwo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incwo-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.incwo.com/site/api/webhooks
- group: operate
  title: ''
  type: Roadmap
  url: https://go.incwo.com/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go.incwo.com/privacy-request/
- group: start
  title: ''
  type: Login
  url: https://www.incwo.com/account/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.incwo.com/site/developer
- group: company
  title: ''
  type: Blog
  url: https://go.incwo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/incwo
- group: auth
  href: https://artifacts.apis.io/incwo-com/security/incwo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incwo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incwo.com/
coverage:
  checked: '2026-11-12'
  detail: Developer portal provides reference sheets but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.incwo.com/site/developer
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Incwo provides a comprehensive SaaS platform for French small and medium enterprises, offering invoicing, CRM, stock management, accounting, and AI‑enhanced automation. The solution integrates billing, expense tracking, cash‑flow management, and a marketplace of apps, targeting startups, SMEs, franchises, accountants, and autonomous agents. Incwo emphasizes compliance with French NF certification and supports electronic invoicing, AI assistants, and customizable workflows.
image: https://go.incwo.com/wp-content/uploads/2025/12/Home-TPE-V4-1.png
json_schemas:
- name: GetBillLinesListBusinessFileIdXmlResponse
  property_count: 5
  slug: incwo-com-get-bill-lines-list-business-file-id-xml-response
- name: PostAiHelpdeskHelloMobileBusinessfileidRequest
  property_count: 2
  slug: incwo-com-post-ai-helpdesk-hello-mobile-businessfileid-request
- name: PostMcpRequest
  property_count: 4
  slug: incwo-com-post-mcp-request
- name: PostMcpResponse
  property_count: 3
  slug: incwo-com-post-mcp-response
- name: PostUploadFilesXmlRequest
  property_count: 7
  slug: incwo-com-post-upload-files-xml-request
- name: Post1TicketsRequest
  property_count: 4
  slug: incwo-com-post1-tickets-request
jsonld:
- class_count: 17
  name: Incwo Com Context
  property_count: 42
  slug: incwo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.incwo.com.
  name: Incwo MCP Server
  slug: incwo-com-mcp-yml
modified: '2026-11-12'
name: Incwo
nav: Providers
network: true
overview: 'Incwo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Accounting, CRM, Invoicing, and French Market.


  The Incwo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Incwo''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Incwo API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 1
  slug: incwo-com-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 23.7
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 16.7
  previous_composite: 23.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incwo-com/incwo-com-2026-12-08T220330.png
security:
- kind: domain-security
  name: Incwo Domain Security
  slug: incwo-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: incwo-com
tags:
- Software-as-a-Service
- Accounting
- CRM
- Invoicing
- French Market
- Automation
website: https://incwo.com/
---
