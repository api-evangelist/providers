---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'HelpySelf API as documented publicly: 96 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HelpySelf API
  slug: helpyself-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/helpyself-com/plans/helpyself-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helpyself-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/helpyself-com/rules/helpyself-com-rules.yml
  title: ''
  type: Spectral
  url: rules/helpyself-com-rules.yml
- group: design
  href: https://artifacts.apis.io/helpyself-com/json-ld/helpyself-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/helpyself-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/helpyself-com/vocabulary/helpyself-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/helpyself-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/helpyself-com/data-model/helpyself-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/helpyself-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/helpyself-com/conformance/helpyself-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helpyself-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/helpyself-com/llms/helpyself-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helpyself-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/helpyself-com/mcp/helpyself-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/helpyself-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/helpyself-com/hosts/helpyself-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helpyself-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/helpyself-com/vendors/helpyself-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helpyself-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://helpyself.com/c/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helpyself.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://helpyself.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://helpyself.com/signin/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://helpyself.com/c/developer/
- group: auth
  href: https://artifacts.apis.io/helpyself-com/security/helpyself-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helpyself-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helpyself.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helpyself.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://helpyself.com/contact/
created: '2026-11-11'
description: HelpySelf offers hundreds of small, focused online tools that each solve one problem exceptionally well. The platform provides free, fast, and private utilities without requiring sign‑up, uploads, or ads. Users can browse categories, search for specific functions, and use tools instantly in the browser. The service emphasizes privacy, with no tracking or data collection beyond essential analytics, and aims to help individuals and professionals streamline everyday tasks efficiently.
image: https://helpyself.com/og/default.png
json_schemas:
- name: PostApiV1ToolsAgeCalculatorResponse
  property_count: 12
  slug: helpyself-com-post-api-v1-tools-age-calculator-response
- name: PostApiV1ToolsDateDifferenceResponse
  property_count: 16
  slug: helpyself-com-post-api-v1-tools-date-difference-response
- name: PostApiV1ToolsInvoiceGeneratorRequest
  property_count: 12
  slug: helpyself-com-post-api-v1-tools-invoice-generator-request
- name: PostApiV1ToolsPdfCompressResponse
  property_count: 12
  slug: helpyself-com-post-api-v1-tools-pdf-compress-response
- name: PostApiV1ToolsPdfPageNumbersRequest
  property_count: 6
  slug: helpyself-com-post-api-v1-tools-pdf-page-numbers-request
- name: PostApiV1ToolsPizzaDoughCalculatorResponse
  property_count: 14
  slug: helpyself-com-post-api-v1-tools-pizza-dough-calculator-response
jsonld:
- class_count: 120
  name: Helpyself Com Context
  property_count: 298
  slug: helpyself-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at helpyself.com.
  name: HelpySelf MCP Server
  slug: helpyself-com-mcp-yml
modified: '2026-11-11'
name: HelpySelf
nav: Providers
network: true
overview: 'HelpySelf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tools, Free, Privacy, Productivity, and Online.


  The HelpySelf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HelpySelf''s developer surface includes pricing and 18 more developer resources.'
plans:
- name: HelpySelf Plans Pricing
  plan_count: 2
  slug: helpyself-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: HelpySelf API Rules
  rule_count: 34
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 3
  slug: helpyself-com-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 31.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helpyself-com/helpyself-com-2026-12-08T214324.png
security:
- kind: domain-security
  name: HelpySelf Domain Security
  slug: helpyself-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: helpyself-com
tags:
- Tools
- Free
- Privacy
- Productivity
- Online
website: https://helpyself.com/
---
