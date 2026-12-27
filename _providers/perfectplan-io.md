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
  - scopes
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
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://perfectplan.io/functions/v1
  baseurl_source: declared
  description: 'PerfectPlan REST API: backend functions for extracting company data from text or a URL, running the AI founder interview, generating business plans, pitch decks and other documents as server-sent even'
  name: PerfectPlan API
  slug: perfectplan-io-api
- description: Remote MCP server (Streamable HTTP) that lets AI assistants such as Claude, ChatGPT and Cursor list, read, create and update companies, read decks, sessions and generated documents, run the AI intervi
  name: PerfectPlan MCP Server
  slug: perfectplan-io-mcp
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/perfectplan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/perfectplan-io/rate-limits/perfectplan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perfectplan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perfectplan-io/plans/perfectplan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perfectplan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/perfectplan-io/rules/perfectplan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/perfectplan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/perfectplan-io/json-ld/perfectplan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perfectplan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/perfectplan-io/vocabulary/perfectplan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perfectplan-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/perfectplan-io/data-model/perfectplan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perfectplan-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/perfectplan-io/changelog/perfectplan-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/perfectplan-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/perfectplan-io/conventions/perfectplan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perfectplan-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/perfectplan-io/security/perfectplan-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/perfectplan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perfectplan-io/authentication/perfectplan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perfectplan-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/perfectplan-io/scopes/perfectplan-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/perfectplan-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/perfectplan-io/lifecycle/perfectplan-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perfectplan-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/perfectplan-io/conformance/perfectplan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perfectplan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/perfectplan-io/llms/perfectplan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perfectplan-io-llms.txt
- group: build
  href: https://artifacts.apis.io/perfectplan-io/mcp/perfectplan-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/perfectplan-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/perfectplan-io/well-known/perfectplan-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perfectplan-io-security.txt
- group: agent
  href: https://artifacts.apis.io/perfectplan-io/well-known/perfectplan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perfectplan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/perfectplan-io/hosts/perfectplan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perfectplan-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/perfectplan-io/vendors/perfectplan-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perfectplan-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perfectplan-io/security/perfectplan-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perfectplan-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perfectplan-io/security/perfectplan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfectplan-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perfectplan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://perfectplan.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://perfectplan.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://perfectplan.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://perfectplan.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://perfectplan.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://perfectplan.io/signup
- group: start
  title: ''
  type: Login
  url: https://perfectplan.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perfectplan.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perfectplan.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://perfectplan.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://perfectplan.io/privacy
created: '2026-12-25'
description: 'PerfectPlan is an AI platform for startup founders: a short AI interview about the company becomes an investor-ready business plan, pitch deck, one-pager, executive summary, financial model or GTM strategy that founders can edit, export and share. It exposes a REST API of backend functions for document generation, AI interviews, competitor research and credits, and a remote MCP server (Streamable HTTP, OAuth or API key) that lets AI assistants such as Claude and ChatGPT read and edit companies and generate documents.'
image: https://perfectplan.io/og-image.png
json_schemas:
- name: PostFunctionsV1AiInterviewRequest
  property_count: 4
  slug: perfectplan-io-post-functions-v1-ai-interview-request
- name: PostFunctionsV1ContactFormRequest
  property_count: 4
  slug: perfectplan-io-post-functions-v1-contact-form-request
- name: PostFunctionsV1ExtractStyleGuideRequest
  property_count: 4
  slug: perfectplan-io-post-functions-v1-extract-style-guide-request
- name: PostFunctionsV1GenerateDocumentRequest
  property_count: 6
  slug: perfectplan-io-post-functions-v1-generate-document-request
- name: PostFunctionsV1PitchDeckAgentRequest
  property_count: 3
  slug: perfectplan-io-post-functions-v1-pitch-deck-agent-request
- name: PostFunctionsV1ProcessInputRequest
  property_count: 4
  slug: perfectplan-io-post-functions-v1-process-input-request
jsonld:
- class_count: 18
  name: Perfectplan Io Context
  property_count: 31
  slug: perfectplan-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at perfectplan.io requiring OAuth; 19 tools listed.
  name: PerfectPlan MCP Server
  slug: perfectplan-mcp-server
modified: '2026-12-25'
name: PerfectPlan
nav: Providers
network: true
overview: 'PerfectPlan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Business Plans, Pitch Decks, and Startups.


  The PerfectPlan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PerfectPlan''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: PerfectPlan Plans Pricing
  plan_count: 3
  slug: perfectplan-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: PerfectPlan Rate Limits
  slug: perfectplan-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: PerfectPlan API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 1
  slug: perfectplan-io-rules
scopes:
- name: PerfectPlan Scopes
  scope_count: 1
  slug: perfectplan-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    base: 44.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.71
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 52.4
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
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PerfectPlan Authentication
  slug: perfectplan-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PerfectPlan Domain Security
  slug: perfectplan-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: PerfectPlan Vulnerability Disclosure
  slug: perfectplan-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: perfectplan-generate-investor-document
  slug: perfectplan-io-generate-investor-document
  url: https://artifacts.apis.io/perfectplan-io/skills/perfectplan-io-generate-investor-document.md
- name: perfectplan-research-competitor
  slug: perfectplan-io-research-competitor
  url: https://artifacts.apis.io/perfectplan-io/skills/perfectplan-io-research-competitor.md
slug: perfectplan-io
tags:
- Company
- Artificial Intelligence
- Business Plans
- Pitch Decks
- Startups
- MCP
- Document Generation
- Fundraising
website: https://perfectplan.io/
---
