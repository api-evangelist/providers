---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DigiParser Agentic Access
  operation_count: 3
  slug: digiparser-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.digiparser.com
  baseurl_source: declared
  description: Upload documents for extraction.
  name: DigiParser Document processing API
  phrasing_intents:
  - id: uploadFiles
    intent: Upload a file to a parser or classifier
    question: How do I send a scanned document to be parsed?
  phrasing_ops: 1
  slug: digiparser-document-processing-api
- baseURL: https://api.digiparser.com
  baseurl_source: declared
  description: OAuth-protected tools for AI agents.
  name: DigiParser MCP API
  phrasing_intents:
  - id: callMcpTool
    intent: Call an MCP tool over the MCP server
    question: How do I call an MCP tool through the MCP server?
  phrasing_ops: 1
  slug: digiparser-mcp-api
- baseURL: https://api.digiparser.com
  baseurl_source: declared
  description: Discover the parsers available to an API key.
  name: DigiParser Parsers API
  phrasing_intents:
  - id: listParsers
    intent: List parsers available to my API key
    question: Which parsers can my API key access?
  phrasing_ops: 1
  slug: digiparser-parsers-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/digiparser/capabilities/digiparser-capability-edges.yml
  title: DigiParser Business Capability Map
  type: CapabilityMap
  url: capabilities/digiparser-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/digiparser/agentic-access/digiparser-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digiparser-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/digiparser/plans/digiparser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digiparser-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/digiparser/rules/digiparser-rules.yml
  title: ''
  type: Spectral
  url: rules/digiparser-rules.yml
- group: design
  href: https://artifacts.apis.io/digiparser/json-ld/digiparser-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digiparser-context.jsonld
- group: design
  href: https://artifacts.apis.io/digiparser/vocabulary/digiparser-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digiparser-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/digiparser/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/digiparser/data-model/digiparser-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digiparser-data-model.yml
- group: operate
  href: https://artifacts.apis.io/digiparser/changelog/digiparser-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/digiparser-changelog.yml
- group: auth
  href: https://artifacts.apis.io/digiparser/authentication/digiparser-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digiparser-authentication.yml
- group: design
  href: https://artifacts.apis.io/digiparser/errors/digiparser-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digiparser-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digiparser/conformance/digiparser-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digiparser-conformance.yml
- group: agent
  href: https://artifacts.apis.io/digiparser/llms/digiparser-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digiparser-llms.txt
- group: other
  href: https://artifacts.apis.io/digiparser/a2a/digiparser-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/digiparser-a2a.yml
- group: agent
  href: https://artifacts.apis.io/digiparser/mcp/digiparser-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/digiparser-mcp.yml
- group: agent
  href: https://artifacts.apis.io/digiparser/well-known/digiparser-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digiparser-well-known.yml
- group: other
  href: https://artifacts.apis.io/digiparser/hosts/digiparser-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digiparser-hosts.yml
- group: other
  href: https://artifacts.apis.io/digiparser/vendors/digiparser-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digiparser-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.digiparser.com/integrations/webhooks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mintlify
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.digiparser.com/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.digiparser.com</code
- group: auth
  href: https://artifacts.apis.io/digiparser/security/digiparser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digiparser-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digiparser.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.digiparser.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.digiparser.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.digiparser.com/docs/guides/quick-start
- group: operate
  title: ''
  type: Support
  url: https://www.digiparser.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.digiparser.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.digiparser.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.digiparser.com/schedule-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digiparser.com/docs/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digiparser.com/docs/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/digiparser/terms/digiparser-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digiparser-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digiparser/privacy/digiparser-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digiparser-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digiparser/eligibility/digiparser-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digiparser-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/digiparser/ai-preferences/digiparser-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/digiparser-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/digiparser/data-license/digiparser-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digiparser-data-license.yml
created: '2026-10-30'
description: DigiParser provides AI‑powered document parsing and data extraction services for invoices, receipts, contracts, bank statements, and more. Its cloud‑based platform lets developers integrate OCR, classification, and custom field extraction via a RESTful API, supporting multiple regions with dedicated endpoints. The service offers robust rate limits, webhook notifications, and an MCP server for AI agents, enabling automated workflows across finance, logistics, and insurance sectors.
finops:
- has_sources: true
  method: derived
  name: DigiParser Finops
  primary_unit: ''
  service_category: ''
  slug: digiparser-finops
  template: true
image: https://www.digiparser.com/favicon.ico
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: digiparser-json-rpc-request
jsonld:
- class_count: 2
  name: Digiparser Context
  property_count: 8
  slug: digiparser-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.digiparser.com requiring OAuth.
  name: DigiParser MCP Server
  slug: digiparser-mcp-yml
modified: '2026-10-30'
name: DigiParser
nav: Providers
network: true
overview: 'DigiParser publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Document processing API, MCP API, and Parsers API. Tagged areas include Company, Document Processing, Automation, Data Extraction, and Artificial Intelligence.


  The DigiParser catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DigiParser''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: DigiParser Plans Pricing
  plan_count: 3
  slug: digiparser-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: DigiParser API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: digiparser-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.96
  coverage:
    artifact_dirs: 44
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 55.9
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/digiparser/digiparser-2026-11-03T130703.png
security:
- kind: authentication
  name: DigiParser Authentication
  slug: digiparser-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DigiParser Domain Security
  slug: digiparser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: call-mcp-tool
  slug: call-mcp-tool
  url: https://artifacts.apis.io/digiparser/skills/call-mcp-tool.md
- name: list-parsers
  slug: list-parsers
  url: https://artifacts.apis.io/digiparser/skills/list-parsers.md
- name: upload-files
  slug: upload-files
  url: https://artifacts.apis.io/digiparser/skills/upload-files.md
slug: digiparser
tags:
- Company
- Document Processing
- Automation
- Data Extraction
- Artificial Intelligence
website: https://www.digiparser.com/
---
