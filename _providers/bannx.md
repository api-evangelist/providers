---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Bannx Agentic Access
  operation_count: 24
  slug: bannx-agentic-access
  summary_line: 24 operations · 8 acting
api_count: 1
apis:
- baseURL: https://bannx.com
  baseurl_source: declared
  description: The Brands API from Bannx, for brands.
  name: Bannx Brands API
  slug: bannx-brands-api
- baseURL: https://bannx.com
  baseurl_source: declared
  description: The Content API from Bannx, for content.
  name: Bannx Content API
  slug: bannx-content-api
- baseURL: https://bannx.com
  baseurl_source: declared
  description: The Creatives API from Bannx, for creatives.
  name: Bannx Creatives API
  slug: bannx-creatives-api
- baseURL: https://bannx.com
  baseurl_source: declared
  description: The Integrations API from Bannx, for integrations.
  name: Bannx Integrations API
  slug: bannx-integrations-api
- baseURL: https://bannx.com
  baseurl_source: declared
  description: The Templates API from Bannx, for templates.
  name: Bannx Templates API
  slug: bannx-templates-api
- baseURL: https://bannx.com
  baseurl_source: declared
  description: The Verified documents API from Bannx, for verified documents.
  name: Bannx Verified documents API
  slug: bannx-verified-documents-api
- baseURL: https://bannx.com
  baseurl_source: declared
  description: The Workflows API from Bannx, for workflows.
  name: Bannx Workflows API
  slug: bannx-workflows-api
artifact_total: 24
asyncapis:
- description: ''
  name: Bannx Webhooks
  slug: bannx-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bannx/agentic-access/bannx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bannx-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/bannx/plans/bannx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bannx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bannx/rules/bannx-rules.yml
  title: ''
  type: Spectral
  url: rules/bannx-rules.yml
- group: design
  href: https://artifacts.apis.io/bannx/json-ld/bannx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bannx-context.jsonld
- group: design
  href: https://artifacts.apis.io/bannx/vocabulary/bannx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bannx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bannx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bannx/asyncapi/bannx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bannx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bannx/data-model/bannx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bannx-data-model.yml
- group: design
  href: https://artifacts.apis.io/bannx/conventions/bannx-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bannx-conventions.yml
- group: design
  href: https://artifacts.apis.io/bannx/conventions/bannx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bannx-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bannx/authentication/bannx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bannx-authentication.yml
- group: design
  href: https://artifacts.apis.io/bannx/errors/bannx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bannx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bannx/conformance/bannx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bannx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bannx/llms/bannx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bannx-llms.txt
- group: agent
  href: https://artifacts.apis.io/bannx/mcp/bannx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bannx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bannx/well-known/bannx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bannx-well-known.yml
- group: other
  href: https://artifacts.apis.io/bannx/hosts/bannx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bannx-hosts.yml
- group: other
  href: https://artifacts.apis.io/bannx/vendors/bannx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bannx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bannx.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://bannx.com/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bannx.com/templates/category/developer
- group: auth
  href: https://artifacts.apis.io/bannx/security/bannx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bannx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bannx.com
- group: docs
  title: ''
  type: Documentation
  url: https://bannx.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://bannx.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://bannx.com/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bannx.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://bannx.com/contact/sales
- group: start
  title: ''
  type: SignUp
  url: https://bannx.com/signup
- group: company
  title: ''
  type: Blog
  url: https://bannx.com/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bannx.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bannx.com/.well-known/skills/index.json
created: '2026-12-07'
description: Bannx is a creative automation platform that lets developers render on‑brand images, PDFs, videos and HTML ads from templates via a REST API or AI agents. Users can customize designs with variables, batch render from spreadsheets, and integrate with tools like Zapier or n8n. The service offers a free tier with 100 renders per month and paid plans starting at $15 for 1,000 credits, targeting marketers, designers and developers needing scalable visual content generation.
image: https://bannx.com/og/default.png?v=2
json_schemas:
- name: Brand
  property_count: 9
  slug: bannx-brand
- name: PublicTemplate
  property_count: 22
  slug: bannx-public-template
- name: RenderResult
  property_count: 17
  slug: bannx-render-result
- name: SignedRenderOptions
  property_count: 11
  slug: bannx-signed-render-options
jsonld:
- class_count: 5
  name: Bannx Context
  property_count: 55
  slug: bannx-context
layout: provider
mcp_servers:
- description: Remote MCP server at bannx.com.
  name: Bannx MCP Server
  slug: bannx-mcp-yml
modified: '2026-12-07'
name: Bannx
nav: Providers
network: true
overview: 'Bannx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Brands API, Content API, Creatives API, and 4 more. Tagged areas include Creative Automation, Design, Rendering API, Marketing Tools, and AI Integration.


  The Bannx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bannx''s developer surface includes authentication, documentation, pricing, API reference, support, signup flow, engineering blog, and 25 more developer resources.'
plans:
- name: Bannx Plans Pricing
  plan_count: 4
  slug: bannx-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Bannx API Rules
  rule_count: 67
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 9
  slug: bannx-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bannx Authentication
  slug: bannx-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Bannx Domain Security
  slug: bannx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: bannx-creatives-bulk-render
  slug: bannx-creatives-bulk-render
  url: https://artifacts.apis.io/bannx/skills/bannx-creatives-bulk-render.md
- name: render
  slug: bannx-render
  url: https://artifacts.apis.io/bannx/skills/bannx-render.md
- name: bannx-run-workflow-and-check-status
  slug: bannx-run-workflow-and-check-status
  url: https://artifacts.apis.io/bannx/skills/bannx-run-workflow-and-check-status.md
- name: bannx-subscribe-manage-event
  slug: bannx-subscribe-manage-event
  url: https://artifacts.apis.io/bannx/skills/bannx-subscribe-manage-event.md
- name: bannx-verify-and-report-document
  slug: bannx-verify-and-report-document
  url: https://artifacts.apis.io/bannx/skills/bannx-verify-and-report-document.md
slug: bannx
tags:
- Creative Automation
- Design
- Rendering API
- Marketing Tools
- AI Integration
website: https://bannx.com
---
