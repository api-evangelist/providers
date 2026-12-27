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
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1) that lets AI clients such as ChatGPT, Claude, Claude Code and Codex save HTML as Convika pages, return private preview links, publish them, and read visi
  name: Convika MCP Server
  slug: convika-mcp-server
- baseURL: https://api.convika.com/v1/api
  baseurl_source: declared
  description: REST API for publishing pages from a terminal, a script, a CI job or a coding agent. It creates a page from an HTML file or a .zip, saves new versions, publishes and unpublishes, and lists or reads th
  name: Convika API
  slug: convika-com-api
artifact_total: 17
asyncapis:
- description: ''
  name: Convika Com Webhooks
  slug: convika-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/convika-com/rules/convika-com-rules.yml
  title: ''
  type: Spectral
  url: rules/convika-com-rules.yml
- group: design
  href: https://artifacts.apis.io/convika-com/json-ld/convika-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/convika-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/convika-com/vocabulary/convika-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/convika-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/convika-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/convika-com/asyncapi/convika-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/convika-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/convika-com/data-model/convika-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/convika-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/convika-com/errors/convika-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convika-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/convika-com/mcp/convika-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/convika-com-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/convika-com/rate-limits/convika-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convika-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convika-com/plans/convika-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convika-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convika-com/conventions/convika-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/convika-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/convika-com/conventions/convika-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convika-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convika-com/authentication/convika-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convika-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/convika-com/scopes/convika-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/convika-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/convika-com/conformance/convika-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convika-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/convika-com/llms/convika-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convika-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/convika-com/mcp/convika-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convika-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/convika-com/well-known/convika-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convika-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/convika-com/hosts/convika-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/convika-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/convika-com/integrations/convika-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/convika-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convika-com/vendors/convika-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/convika-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convika-com/security/convika-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convika-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convika.com/
- group: docs
  title: ''
  type: Documentation
  url: https://convika.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://convika.com/blog/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://convika.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://convika.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://convika.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://app.convika.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.convika.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convika.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convika.com/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/convika_ai
- group: commercial
  href: https://artifacts.apis.io/convika-com/terms/convika-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convika-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convika-com/privacy/convika-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convika-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convika-com/eligibility/convika-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convika-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/convika-com/ai-preferences/convika-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/convika-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/convika-com/data-license/convika-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convika-com-data-license.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://convika.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://convika.com/subprocessors/
- group: other
  title: ''
  type: DataResidency
  url: https://convika.com/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://convika.com/cookies/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://convika.com/terms/
- group: other
  title: ''
  type: ExitAssistance
  url: https://convika.com/terms/
- group: docs
  title: ''
  type: APIReference
  url: https://convika.com/docs/api/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tomoyaf/convika-mcp
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://registry.modelcontextprotocol.io/openapi.json
  - status: 401
    url: https://mcp.convika.com/mcp
  - status: 200
    url: https://convika.com/
  reason: partner-login
  state: gated
created: '2026-11-04'
description: Convika is a web publishing service that turns HTML files and landing pages made with AI tools such as ChatGPT, Claude, or Gemini into public links anyone can open. Users upload a file, generate a page in the dashboard, save one from an MCP client or the ChatGPT plugin, or send it through a REST API with an API key. Pages get a private preview, then publish to a convika.page URL or a custom domain, with visitor analytics and forms. The Free plan publishes up to 10 pages at once with 10,000 page views a month and 3 custom domains; Pro is $12 a month.
image: https://convika.com/og-card-en.png
json_schemas:
- name: PageHtml
  property_count: 2
  slug: convika-com-page-html
- name: Page
  property_count: 9
  slug: convika-com-page
- name: PageUpload
  property_count: 2
  slug: convika-com-page-upload
- name: PageWithPreview
  property_count: 10
  slug: convika-com-page-with-preview
jsonld:
- class_count: 4
  name: Convika Com Context
  property_count: 13
  slug: convika-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.convika.com over streamable HTTP requiring OAuth; 57 tools listed.
  name: Convika MCP Server
  slug: com-convika-convika
modified: '2026-12-24'
name: Convika
nav: Providers
network: true
overview: 'Convika is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Hosting, HTML Publishing, Landing Pages, and MCP.


  The Convika catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Convika''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, signup flow, and 39 more developer resources.'
plans:
- name: Convika Plans Pricing
  plan_count: 4
  slug: convika-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 8
  name: Convika Rate Limits
  slug: convika-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Convika API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 1
  slug: convika-com-rules
scopes:
- name: Convika Scopes
  scope_count: 2
  slug: convika-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.9
      facet: regulatory
      mean: 15.1
      score: 47.8
      weight: 0.15
    base: 48.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.03
  coverage:
    artifact_dirs: 32
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.7
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 32.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    conformance: first-party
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
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Convika Authentication
  slug: convika-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Convika Domain Security
  slug: convika-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: publish-html-with-convika-rest-api
  slug: convika-com-publish-html-with-rest-api
  url: https://artifacts.apis.io/convika-com/skills/convika-com-publish-html-with-rest-api.md
- name: publish-page
  slug: convika-com-publish-page
  url: https://artifacts.apis.io/convika-com/skills/convika-com-publish-page.md
slug: convika-com
tags:
- Company
- Web Hosting
- HTML Publishing
- Landing Pages
- MCP
- Artificial Intelligence
- Forms
- Analytics
website: https://convika.com/
---
