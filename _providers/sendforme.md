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
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: SendForMe Agentic Access
  operation_count: 16
  slug: sendforme-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The Account API from SendForMe, for account.
  name: SendForMe Account API
  slug: sendforme-account-api
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The Addresses API from SendForMe, for addresses.
  name: SendForMe Addresses API
  slug: sendforme-addresses-api
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The Guides API from SendForMe, for guides.
  name: SendForMe Guides API
  slug: sendforme-guides-api
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The Letters API from SendForMe, for letters.
  name: SendForMe Letters API
  slug: sendforme-letters-api
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The Pricing API from SendForMe, for pricing.
  name: SendForMe Pricing API
  slug: sendforme-pricing-api
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The Setups API from SendForMe, for setups.
  name: SendForMe Setups API
  slug: sendforme-setups-api
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The U API from SendForMe, for u.
  name: SendForMe U API
  slug: sendforme-u-api
- baseURL: https://sendforme.co
  baseurl_source: declared
  description: The Uploads API from SendForMe, for uploads.
  name: SendForMe Uploads API
  slug: sendforme-uploads-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/sendforme/agentic-access/sendforme-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sendforme-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sendforme/rules/sendforme-rules.yml
  title: ''
  type: Spectral
  url: rules/sendforme-rules.yml
- group: design
  href: https://artifacts.apis.io/sendforme/json-ld/sendforme-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendforme-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendforme/vocabulary/sendforme-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendforme-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendforme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendforme/data-model/sendforme-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendforme-data-model.yml
- group: design
  href: https://artifacts.apis.io/sendforme/conventions/sendforme-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendforme-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendforme/conventions/sendforme-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendforme-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendforme/errors/sendforme-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendforme-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendforme/conformance/sendforme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendforme-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sendforme/llms/sendforme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendforme-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendforme/mcp/sendforme-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendforme-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sendforme/well-known/sendforme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendforme-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendforme/hosts/sendforme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendforme-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sendforme.co/news
- group: start
  title: ''
  type: GettingStarted
  url: https://sendforme.co/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/sendforme/authentication/sendforme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendforme-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendforme/security/sendforme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendforme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sendforme.co/?ref=apis
- group: docs
  title: ''
  type: Documentation
  url: https://sendforme.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sendforme.co/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://sendforme.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendforme.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendforme.co/privacy
- group: company
  title: ''
  type: About
  url: https://sendforme.co/about
created: '2026-12-04'
description: SendForMe enables AI agents to generate, print, and mail real paper letters via USPS. Users can provide a PDF or let the AI draft the content, choose mailing options such as First‑Class or Certified Mail, and track delivery proof. The service is built by Great Work LLC and integrates with popular AI assistants like Claude, ChatGPT, and Codex, offering templates for legal and personal correspondence.
image: https://sendforme.co/og.png
json_schemas:
- name: Letter
  property_count: 26
  slug: sendforme-letter
jsonld:
- class_count: 2
  name: Sendforme Context
  property_count: 34
  slug: sendforme-context
layout: provider
mcp_servers:
- description: Remote MCP server at sendforme.co.
  name: SendForMe MCP Server
  slug: sendforme-mcp-yml
modified: '2026-12-04'
name: SendForMe
nav: Providers
network: true
overview: 'SendForMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Addresses API, Guides API, and 5 more. Tagged areas include Company, Artificial Intelligence, Mail, Automation, and Legal.


  The SendForMe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SendForMe''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: SendForMe Plans Pricing
  plan_count: 1
  slug: sendforme-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: SendForMe API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: sendforme-rules
score:
  band: developing
  composite: 43.2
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
    base: 43.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.24
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 58.6
    developer_ergonomics: 50.6
    discoverability: 76.7
    operational_transparency: 0.0
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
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
security:
- kind: authentication
  name: SendForMe Authentication
  slug: sendforme-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SendForMe Domain Security
  slug: sendforme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: sendforme-send-letter
  slug: sendforme-send-letter
  url: https://artifacts.apis.io/sendforme/skills/sendforme-send-letter.md
slug: sendforme
tags:
- Company
- Artificial Intelligence
- Mail
- Automation
- Legal
website: https://sendforme.co/?ref=apis
---
