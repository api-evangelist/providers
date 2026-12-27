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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://paperpipe.amaryx.com
  baseurl_source: declared
  description: 'REST API for PDF operations: merge PDFs, split by ranges or page count, reorder/delete/rotate pages, compress, convert images and office documents to PDF, render PDF pages as images, extract the text '
  name: paperpipe API
  slug: paperpipe-api
- description: Remote MCP server over Streamable HTTP exposing the paperpipe PDF operations as agent tools (merge_pdfs, split_pdf, organize_pdf, compress_pdf, images_to_pdf, pdf_to_images, pdf_to_text, office_to_pdf
  name: paperpipe MCP Server
  slug: paperpipe-mcp
- description: Public remote MCP server (Streamable HTTP, no key, limited to 20 requests a minute) answering questions about SaaS vendors' GDPR subprocessor lists, recent subprocessor changes and verified AI data-us
  name: Subtrail MCP Server
  slug: subtrail-mcp
- description: Remote MCP server (Streamable HTTP, bearer token prefixed tack_) that lets coding agents list projects, list and read website feedback comments (with CSS selector, HTML snippet, viewport and console e
  name: Tack MCP Server
  slug: tack-mcp
- description: Free unauthenticated JSON endpoint that checks how readable a web page is for AI crawlers and assistants (llms.txt, AI crawler rules in robots.txt, text without JavaScript, structured data) and return
  name: LLM Readiness Check API
  slug: llm-check-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/amaryx-com/rate-limits/amaryx-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amaryx-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amaryx-com/plans/amaryx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amaryx-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/amaryx-com/rules/amaryx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/amaryx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/amaryx-com/json-ld/amaryx-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amaryx-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/amaryx-com/vocabulary/amaryx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amaryx-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amaryx-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amaryx-com/data-model/amaryx-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amaryx-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/amaryx-com/conventions/amaryx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amaryx-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/amaryx-com/security/amaryx-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/amaryx-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amaryx-com/authentication/amaryx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amaryx-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/amaryx-com/lifecycle/amaryx-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amaryx-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amaryx-com/lifecycle/amaryx-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amaryx-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amaryx-com/errors/amaryx-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amaryx-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amaryx-com/conformance/amaryx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amaryx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amaryx-com/llms/amaryx-com-paperpipe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amaryx-com-paperpipe-llms.txt
- group: agent
  href: https://artifacts.apis.io/amaryx-com/llms/amaryx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amaryx-com-llms.txt
- group: build
  href: https://artifacts.apis.io/amaryx-com/mcp/amaryx-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/amaryx-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amaryx-com/mcp/amaryx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amaryx-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amaryx-com/well-known/amaryx-com-tack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amaryx-com-tack-security.txt
- group: auth
  href: https://artifacts.apis.io/amaryx-com/well-known/amaryx-com-subtrail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amaryx-com-subtrail-security.txt
- group: auth
  href: https://artifacts.apis.io/amaryx-com/well-known/amaryx-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amaryx-com-security.txt
- group: auth
  href: https://artifacts.apis.io/amaryx-com/well-known/amaryx-com-praisewall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amaryx-com-praisewall-security.txt
- group: auth
  href: https://artifacts.apis.io/amaryx-com/well-known/amaryx-com-paperpipe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amaryx-com-paperpipe-security.txt
- group: auth
  href: https://artifacts.apis.io/amaryx-com/well-known/amaryx-com-mcpwatch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amaryx-com-mcpwatch-security.txt
- group: agent
  href: https://artifacts.apis.io/amaryx-com/well-known/amaryx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amaryx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/amaryx-com/hosts/amaryx-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amaryx-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/amaryx-com/integrations/amaryx-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/amaryx-com-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://amaryx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://paperpipe.amaryx.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://paperpipe.amaryx.com/docs.html#operations
- group: start
  title: ''
  type: GettingStarted
  url: https://paperpipe.amaryx.com/docs.html#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://paperpipe.amaryx.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://paperpipe.amaryx.com/#start
- group: company
  title: ''
  type: Blog
  url: https://amaryx.com/writing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amaryx.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paperpipe.amaryx.com/terms
- group: operate
  title: ''
  type: Support
  url: mailto:hello@amaryx.com
- group: auth
  href: https://artifacts.apis.io/amaryx-com/security/amaryx-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amaryx-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amaryx-com/security/amaryx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amaryx-com-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://subtrail.amaryx.com/p/amaryx
- group: other
  title: ''
  type: DataResidency
  url: https://paperpipe.amaryx.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://amaryx.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://paperpipe.amaryx.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://paperpipe.amaryx.com/mcp
  - status: 200
    url: https://amaryx.com/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Amaryx is a one-person software studio in Espoo, Finland, making focused developer tools hosted in Germany. Its paperpipe product is a PDF operations API and remote MCP server (merge, split, organize, compress, convert images and office documents to PDF, render PDFs as images and extract text), alongside Tack (click-to-comment website feedback with an MCP server), Subtrail (GDPR subprocessor change tracking with a public MCP server), mcpwatch (MCP server uptime and tool-change monitoring), praisewall (testimonial walls), forgetme (a GDPR data subject request inbox) and a free LLM readiness check with a JSON endpoint.
json_schemas:
- name: GetApiV1UsageResponse
  property_count: 2
  slug: amaryx-com-get-api-v1-usage-response
- name: PostApiV1OpRequest
  property_count: 11
  slug: amaryx-com-post-api-v1-op-request
jsonld:
- class_count: 8
  name: Amaryx Com Context
  property_count: 13
  slug: amaryx-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at paperpipe.amaryx.com over streamable HTTP requiring an API key; 8 tools listed.
  name: Amaryx MCP Server
  slug: paperpipe
modified: '2026-12-24'
name: Amaryx
nav: Providers
network: true
overview: 'Amaryx is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including paperpipe API, and 4 more. Tagged areas include Company, PDF, Document Conversion, MCP, and GDPR.


  The Amaryx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amaryx''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 36 more developer resources.'
plans:
- name: Amaryx Plans Pricing
  plan_count: 4
  slug: amaryx-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 7
  name: Amaryx Rate Limits
  slug: amaryx-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Amaryx API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: amaryx-com-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.59
      facet: regulatory
      mean: 15.1
      score: 45.7
      weight: 0.15
    base: 46.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 87.8
    catalog_earned_first_party: 24.0
    catalog_gap: 27.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 45.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Amaryx Authentication
  slug: amaryx-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Amaryx Domain Security
  slug: amaryx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amaryx Vulnerability Disclosure
  slug: amaryx-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: process-pdfs
  slug: amaryx-com-process-pdfs
  url: https://artifacts.apis.io/amaryx-com/skills/amaryx-com-process-pdfs.md
slug: amaryx-com
tags:
- Company
- PDF
- Document Conversion
- MCP
- GDPR
- Developer Tools
- AI Agents
- Privacy
website: https://amaryx.com/
---
