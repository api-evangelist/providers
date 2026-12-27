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
    error_semantics: derived
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://bugsniffer.io/api/v1
  baseurl_source: declared
  description: 'The Sniff Score API scores a deployed web app''s homepage: POST a URL to /api/v1/score with a free Bearer key, then poll /api/v1/score/{id} for a 0-100 score, verdict, detected platform, findings and a'
  name: Bugsniffer Sniff Score API
  slug: bugsniffer-io-api
- description: Read-only Streamable HTTP MCP server for Watchdog members, authorised with OAuth 2.1 + PKCE or a Bearer key, exposing uptime status, alerts, issue detail and the latest homepage Sniff Score to AI assi
  name: Bugsniffer Watchdog Remote MCP Server
  slug: bugsniffer-io-watchdog-mcp
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/bugsniffer-io/integrations/bugsniffer-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bugsniffer-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/bugsniffer-io/rate-limits/bugsniffer-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bugsniffer-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bugsniffer-io/plans/bugsniffer-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bugsniffer-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bugsniffer-io/rules/bugsniffer-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bugsniffer-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bugsniffer-io/json-ld/bugsniffer-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bugsniffer-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bugsniffer-io/vocabulary/bugsniffer-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bugsniffer-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bugsniffer-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bugsniffer-io/data-model/bugsniffer-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bugsniffer-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/bugsniffer-io/cli/bugsniffer-io-cli.yml
  title: ''
  type: CLI
  url: cli/bugsniffer-io-cli.yml
- group: design
  href: https://artifacts.apis.io/bugsniffer-io/conventions/bugsniffer-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bugsniffer-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bugsniffer-io/authentication/bugsniffer-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bugsniffer-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bugsniffer-io/scopes/bugsniffer-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bugsniffer-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bugsniffer-io/errors/bugsniffer-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bugsniffer-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bugsniffer-io/conformance/bugsniffer-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bugsniffer-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bugsniffer-io/llms/bugsniffer-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bugsniffer-io-llms.txt
- group: build
  href: https://artifacts.apis.io/bugsniffer-io/mcp/bugsniffer-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bugsniffer-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bugsniffer-io/mcp/bugsniffer-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bugsniffer-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bugsniffer-io/well-known/bugsniffer-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bugsniffer-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bugsniffer-io/hosts/bugsniffer-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bugsniffer-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/bugsniffer-io/vendors/bugsniffer-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bugsniffer-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bugsniffer-io/packages/bugsniffer-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bugsniffer-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bugsniffer-io/packages/bugsniffer-io-packages.yml
  title: ''
  type: Packages
  url: packages/bugsniffer-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bugsniffer-io/security/bugsniffer-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bugsniffer-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bugsniffer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bugsniffer.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://bugsniffer.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://bugsniffer.io/blog/
- group: start
  title: ''
  type: Login
  url: https://bugsniffer.io/orders/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://bugsniffer.io/score/api-key
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bugsniffer.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bugsniffer.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://bugsniffer.io/smoke
- group: company
  title: ''
  type: Partners
  url: https://bugsniffer.io/partners
- group: operate
  title: ''
  type: Support
  url: mailto:support@bugsniffer.io
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bugsniffer-io/bugsniffer-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bugsniffer.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://bugsniffer.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://bugsniffer.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://bugsniffer.io/api/mcp
  - status: 200
    url: https://bugsniffer.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Bugsniffer, operated by Nion Enterprises, is 24/7 website monitoring (Watchdog) plus AI-run functional QA for web apps (Smoke and Deep). Watchdog checks uptime every five minutes, SSL and domain expiry, Google Web Risk, leaked live API keys, homepage and form hijacks, DNS records and contact-form delivery, with email, WhatsApp and SMS alerts. Developers can call the free Sniff Score API to score a deployed app's homepage, use the bugsniffer npm CLI and stdio MCP server, and Watchdog members can connect AI assistants to a read-only remote MCP server over OAuth 2.1.
image: https://bugsniffer.io/assets/og.jpg
json_schemas:
- name: PostApiV1ScoreRequest
  property_count: 1
  slug: bugsniffer-io-post-api-v1-score-request
- name: PostApiV1ScoreResponse
  property_count: 4
  slug: bugsniffer-io-post-api-v1-score-response
jsonld:
- class_count: 3
  name: Bugsniffer Io Context
  property_count: 7
  slug: bugsniffer-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at bugsniffer.io requiring OAuth.
  name: Bugsniffer MCP servers
  slug: bugsniffer-mcp-servers
modified: '2026-12-24'
name: Bugsniffer
nav: Providers
network: true
overview: 'Bugsniffer is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Sniff Score API, and 1 more. Tagged areas include Company, Website Monitoring, Uptime Monitoring, QA Testing, and Web Testing.


  The Bugsniffer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bugsniffer''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, signup flow, pricing, and 31 more developer resources.'
plans:
- name: Bugsniffer Plans Pricing
  plan_count: 5
  slug: bugsniffer-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Bugsniffer Rate Limits
  slug: bugsniffer-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Bugsniffer API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: bugsniffer-io-rules
scopes:
- name: Bugsniffer Scopes
  scope_count: 1
  slug: bugsniffer-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    base: 43.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.63
  coverage:
    artifact_dirs: 25
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 33.3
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
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bugsniffer Authentication
  slug: bugsniffer-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Bugsniffer Domain Security
  slug: bugsniffer-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: bugsniffer-io-sniff-score
  slug: bugsniffer-io-sniff-score
  url: https://artifacts.apis.io/bugsniffer-io/skills/bugsniffer-io-sniff-score.md
slug: bugsniffer-io
tags:
- Company
- Website Monitoring
- Uptime Monitoring
- QA Testing
- Web Testing
- MCP
- Developer Tools
website: https://bugsniffer.io/
---
