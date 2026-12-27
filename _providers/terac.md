---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Terac Agentic Access
  operation_count: 40
  slug: terac-agentic-access
  summary_line: 40 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server exposing the Terac External API as tools for Claude, ChatGPT, Claude Code, Cursor, VS Code and other MCP clients, so an assistant can price, launch and review stud
  name: Terac MCP Server
  slug: terac-mcp-server
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: Ask Terac to price an audience and task before you build an opportunity for it.
  name: Terac Feasibility API
  slug: terac-feasibility-api
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: The audience filters an opportunity can target, and the values each one accepts.
  name: Terac Filters API
  slug: terac-filters-api
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: Time experts tracked working on an opportunity, per person and date.
  name: Terac Hours API
  slug: terac-hours-api
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: Studies you draft, launch, pause, resume and stop; launching charges your balance and starts recruiting.
  name: Terac Opportunities API
  slug: terac-opportunities-api
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: 'The organization your API key belongs to: its balance, dashboard links and operating guide.'
  name: Terac Organizations API
  slug: terac-organizations-api
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: Folders that group an organization's opportunities.
  name: Terac Projects API
  slug: terac-projects-api
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: Participants' work on an opportunity, your review of it, and the applicants waiting on your invite decision.
  name: Terac Submissions API
  slug: terac-submissions-api
- baseURL: https://terac.com/api/external/v2
  baseurl_source: declared
  description: Subscriptions that push signed event notifications to your URL, their signing secrets, and the delivery log.
  name: Terac Webhooks API
  slug: terac-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Terac Webhooks
  slug: terac-webhooks
common:
- group: design
  href: https://artifacts.apis.io/terac/asyncapi/terac-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/terac-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/terac/agentic-access/terac-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terac-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/terac/rate-limits/terac-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terac-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/terac/rules/terac-rules.yml
  title: ''
  type: Spectral
  url: rules/terac-rules.yml
- group: design
  href: https://artifacts.apis.io/terac/json-ld/terac-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/terac-context.jsonld
- group: design
  href: https://artifacts.apis.io/terac/vocabulary/terac-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/terac-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/terac/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/terac/data-model/terac-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terac-data-model.yml
- group: operate
  href: https://artifacts.apis.io/terac/changelog/terac-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terac-changelog.yml
- group: design
  href: https://artifacts.apis.io/terac/conventions/terac-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terac-conventions.yml
- group: start
  href: https://artifacts.apis.io/terac/sandbox/terac-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/terac-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.terac.com/
- group: auth
  href: https://artifacts.apis.io/terac/security/terac-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/terac-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/terac/scopes/terac-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/terac-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.terac.com/
- group: design
  href: https://artifacts.apis.io/terac/lifecycle/terac-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terac/errors/terac-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terac-problem-types.yml
- group: design
  href: https://artifacts.apis.io/terac/conformance/terac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terac-conformance.yml
- group: other
  href: https://artifacts.apis.io/terac/overlays/terac-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/terac-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/terac/llms/terac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terac-llms.txt
- group: build
  href: https://artifacts.apis.io/terac/mcp/terac-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/terac-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/terac/mcp/terac-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/terac-mcp.yml
- group: auth
  href: https://artifacts.apis.io/terac/well-known/terac-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/terac-security.txt
- group: agent
  href: https://artifacts.apis.io/terac/well-known/terac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terac-well-known.yml
- group: other
  href: https://artifacts.apis.io/terac/hosts/terac-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terac-hosts.yml
- group: build
  href: https://artifacts.apis.io/terac/integrations/terac-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/terac-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/terac/vendors/terac-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/terac-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.terac.com/
- group: auth
  title: ''
  type: Security
  url: https://terac.com/legal/security
- group: auth
  href: https://artifacts.apis.io/terac/authentication/terac-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terac-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://terac.com/
- group: docs
  title: ''
  type: Documentation
  url: https://terac.com/docs/developers/guides
- group: docs
  title: ''
  type: APIReference
  url: https://terac.com/docs/developers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://terac.com/docs/researchers/getting-started
- group: operate
  title: ''
  type: Support
  url: https://terac.com/help
- group: company
  title: ''
  type: Blog
  url: https://terac.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TeracAI
- group: commercial
  title: ''
  type: Pricing
  url: https://terac.com/docs/researchers/finance/pricing
- group: start
  title: ''
  type: Login
  url: https://terac.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terac.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terac.com/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://terac.com/whats-new
- group: operate
  title: ''
  type: Contact
  url: https://terac.com/contact
- group: auth
  href: https://artifacts.apis.io/terac/security/terac-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/terac-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/terac/security/terac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terac-domain-security.yml
created: '2026-12-21'
description: Terac (Terac Inc.) is AI-native panel infrastructure that recruits, screens and delivers identity-verified human experts and participants for market research, user research, academic research and AI training and evaluation work. Its External API (v2, beta) gives organizations programmatic control over projects, audience filters, feasibility and pricing requests, opportunity drafts and their launch/pause/resume/stop lifecycle, applicant and submission review, tracked hours, and signed webhooks for submission events. The same surface is exposed to AI assistants through a remote MCP server at https://terac.com/api/mcp, with API-key or OAuth authentication, and as apps in the Claude and ChatGPT directories.
image: https://terac.com/api/og?title=Terac%20%7C%20Get%20paid%20for%20your%20expertise&type=homepage
jsonld:
- class_count: 8
  name: Terac Context
  property_count: 4
  slug: terac-context
layout: provider
mcp_servers:
- description: Remote MCP server at terac.com over streamable HTTP requiring OAuth; 26 tools listed.
  name: Terac MCP server
  slug: terac-mcp-server
modified: '2026-12-24'
name: Terac
nav: Providers
network: true
overview: 'Terac publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Feasibility API, Filters API, Hours API, and 6 more. Tagged areas include Company, Market Research, User Research, Human Data, and AI Training.


  The Terac catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Terac''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Terac Plans Pricing
  plan_count: 0
  slug: terac-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Terac Rate Limits
  slug: terac-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Terac API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: terac-rules
scopes:
- name: Terac Scopes
  scope_count: 4
  slug: terac-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.87
  coverage:
    artifact_dirs: 29
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 69.0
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
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Terac Authentication
  slug: terac-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Terac Domain Security
  slug: terac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Terac Vulnerability Disclosure
  slug: terac-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Terac Trust Center
  slug: terac-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: terac-launch-a-study
  slug: terac-launch-a-study
  url: https://artifacts.apis.io/terac/skills/terac-launch-a-study.md
- name: terac-price-a-study
  slug: terac-price-a-study
  url: https://artifacts.apis.io/terac/skills/terac-price-a-study.md
- name: terac-review-submissions
  slug: terac-review-submissions
  url: https://artifacts.apis.io/terac/skills/terac-review-submissions.md
- name: terac-webhook-receiver
  slug: terac-webhook-receiver
  url: https://artifacts.apis.io/terac/skills/terac-webhook-receiver.md
slug: terac
tags:
- Company
- Market Research
- User Research
- Human Data
- AI Training
- Expert Network
- Participant Recruitment
- MCP
- Webhook
website: https://terac.com/
---
