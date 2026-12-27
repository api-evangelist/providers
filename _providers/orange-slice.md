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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://www.orangeslice.ai
  baseurl_source: declared
  description: Run any Orange Slice capability or vendor operation (work email and phone lookup, company and people search, LinkedIn enrichment, web search and scraping, AI extraction, PredictLeads, BuiltWith, Insta
  name: Orange Slice API
  slug: orange-slice-api
- description: Remote MCP server that connects Claude Desktop, Cursor, Claude Code or any MCP client to Orange Slice prospecting, enrichment and outreach. OAuth 2.1 with PKCE and dynamic client registration; scope m
  name: Orange Slice MCP Server
  slug: orange-slice-mcp
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/orange-slice/rate-limits/orange-slice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orange-slice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orange-slice/plans/orange-slice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orange-slice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orange-slice/rules/orange-slice-rules.yml
  title: ''
  type: Spectral
  url: rules/orange-slice-rules.yml
- group: design
  href: https://artifacts.apis.io/orange-slice/json-ld/orange-slice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orange-slice-context.jsonld
- group: design
  href: https://artifacts.apis.io/orange-slice/vocabulary/orange-slice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orange-slice-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orange-slice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orange-slice/data-model/orange-slice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orange-slice-data-model.yml
- group: build
  href: https://artifacts.apis.io/orange-slice/cli/orange-slice-cli.yml
  title: ''
  type: CLI
  url: cli/orange-slice-cli.yml
- group: design
  href: https://artifacts.apis.io/orange-slice/conventions/orange-slice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orange-slice-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orange-slice/security/orange-slice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orange-slice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orange-slice/authentication/orange-slice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orange-slice-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orange-slice/scopes/orange-slice-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orange-slice-scopes.yml
- group: design
  href: https://artifacts.apis.io/orange-slice/errors/orange-slice-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/orange-slice-error-codes.yml
- group: design
  href: https://artifacts.apis.io/orange-slice/conformance/orange-slice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orange-slice-conformance.yml
- group: other
  href: https://artifacts.apis.io/orange-slice/overlays/orange-slice-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-slice-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/orange-slice/llms/orange-slice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orange-slice-llms.txt
- group: agent
  href: https://artifacts.apis.io/orange-slice/well-known/orange-slice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orange-slice-well-known.yml
- group: other
  href: https://artifacts.apis.io/orange-slice/hosts/orange-slice-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orange-slice-hosts.yml
- group: build
  href: https://artifacts.apis.io/orange-slice/integrations/orange-slice-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orange-slice-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orange-slice/vendors/orange-slice-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orange-slice-vendors.yml
- group: build
  href: https://artifacts.apis.io/orange-slice/packages/orange-slice-packages.yml
  title: ''
  type: SDKs
  url: packages/orange-slice-packages.yml
- group: build
  href: https://artifacts.apis.io/orange-slice/packages/orange-slice-packages.yml
  title: ''
  type: Packages
  url: packages/orange-slice-packages.yml
- group: auth
  href: https://artifacts.apis.io/orange-slice/security/orange-slice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orange-slice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orangeslice.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.orangeslice.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.orangeslice.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.orangeslice.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.orangeslice.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.orangeslice.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://www.orangeslice.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orangeslice.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orangeslice.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.orangeslice.ai/security
- group: build
  title: ''
  type: Integrations
  url: https://www.orangeslice.ai/repo
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/orangesliceai/shared_invite/zt-4eoiqx17k-M11SE4le3RkVRfQRuG_rrw
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/106441399/
- group: other
  title: ''
  type: X
  url: https://x.com/orangesliceai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.orangeslice.ai/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.orangeslice.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.orangeslice.ai/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.orangeslice.ai/mcp
  - status: 200
    url: https://orangeslice.ai
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Orange Slice, Inc. (orangeslice.ai, Y Combinator-backed) builds an AI-powered B2B prospecting tool: a chat-first smart spreadsheet that finds, qualifies and enriches leads with LinkedIn intelligence, verified work emails and phone numbers, firmographics, funding, tech stack and hiring signals, browser-agent scraping and AI web research. The same outcome-priced capabilities are exposed to developers and agents through an HTTP API (POST /api/v1/run with a Bearer osk_ key), the orangeslice CLI and TypeScript SDK on npm, and an OAuth-protected remote MCP server, with per-capability skill.md documentation indexed from llms.txt.'
image: https://www.orangeslice.ai/og.png
json_schemas:
- name: PostApiV1RunRequest
  property_count: 2
  slug: orange-slice-post-api-v1-run-request
jsonld:
- class_count: 1
  name: Orange Slice Context
  property_count: 2
  slug: orange-slice-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.orangeslice.ai over streamable HTTP requiring OAuth.
  name: Orange Slice
  slug: orange-slice
modified: '2026-12-23'
name: Orange Slice
nav: Providers
network: true
overview: 'Orange Slice is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B Data, Lead Enrichment, Sales Prospecting, and Sales Intelligence.


  The Orange Slice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orange Slice''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Orange Slice Plans Pricing
  plan_count: 4
  slug: orange-slice-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Orange Slice Rate Limits
  slug: orange-slice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Orange Slice API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: orange-slice-rules
scopes:
- name: Orange Slice Scopes
  scope_count: 4
  slug: orange-slice-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    base: 44.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.18
  coverage:
    artifact_dirs: 26
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Orange Slice Authentication
  slug: orange-slice-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Orange Slice Domain Security
  slug: orange-slice-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Orange Slice Vulnerability Disclosure
  slug: orange-slice-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: find-work-email
  slug: orange-slice-find-work-email
  url: https://artifacts.apis.io/orange-slice/skills/orange-slice-find-work-email.md
- name: linkedin-outreach
  slug: orange-slice-linkedin-outreach
  url: https://artifacts.apis.io/orange-slice/skills/orange-slice-linkedin-outreach.md
- name: search-companies
  slug: orange-slice-search-companies
  url: https://artifacts.apis.io/orange-slice/skills/orange-slice-search-companies.md
slug: orange-slice
tags:
- Company
- B2B Data
- Lead Enrichment
- Sales Prospecting
- Sales Intelligence
- AI Agents
- MCP
- CLI
website: https://orangeslice.ai
---
