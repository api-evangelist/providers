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
  band: agent-native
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 3
  name: Behavly Agentic Access
  operation_count: 165
  slug: behavly-io-agentic-access
  summary_line: 165 operations · 96 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) at https://behavly.io/api/mcp with OAuth sign-in or a bearer API key. It exposes the same actions as the Behavly API as tools of the same names, grouped into areas '
  name: Behavly MCP Server
  slug: behavly-mcp-server
- baseURL: https://behavly.io
  baseurl_source: declared
  description: 'Numbers you looked up, drawn as a chart in Behavly''s style: JSON with SVG, or a PNG or SVG image.'
  name: Behavly Charts API
  slug: behavly-io-charts-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: Contacts and leads; patterns Behavly found and ones you describe in plain words (find_pattern); and suppressed addresses.
  name: Behavly Contacts & patterns API
  slug: behavly-io-contacts-patterns-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: Insights on emails, audiences and behaviour, heatmaps, identified and anonymous visitors, and the tracked websites with their snippet.
  name: Behavly Insights & tracking API
  slug: behavly-io-insights-tracking-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: 'The older one-time campaigns, sent from drafts: look them up with their recipients and numbers, review and send drafts waiting for approval, and pause, resume or stop them. New ones can no longer be c'
  name: Behavly One-time campaigns API
  slug: behavly-io-one-time-campaigns-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: 'Pattern Campaigns (once to a group, or always on) and Trigger Campaigns: build the path from a sentence or step by step, check it, activate, pause or stop it, and see who is on it. Also the product ev'
  name: Behavly Pattern & Trigger Campaigns, triggers API
  slug: behavly-io-pattern-trigger-campaigns-triggers-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: 'The senders (addresses on your verified domains) campaigns and Unibox replies send from: their settings, the primary one, pause and resume.'
  name: Behavly Senders API
  slug: behavly-io-senders-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: The workspace, members and invitations, your profile, sending rules, AI and privacy settings, billing, API keys, the audit log and data exports.
  name: Behavly Team & settings API
  slug: behavly-io-team-settings-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: 'Email templates, plain text or designed: designs, subjects and test sends; the saved footers every email ends with; and the brand they use.'
  name: Behavly Templates & brand API
  slug: behavly-io-templates-brand-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: 'Replies in the Unibox: read conversations, draft and send replies, and set lead statuses.'
  name: Behavly Unibox API
  slug: behavly-io-unibox-api
- baseURL: https://behavly.io
  baseurl_source: declared
  description: Who you are, the workspace overview, where things are, and how an approval ended.
  name: Behavly Workspace API
  slug: behavly-io-workspace-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/behavly-io/agentic-access/behavly-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/behavly-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/behavly-io/rate-limits/behavly-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/behavly-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/behavly-io/plans/behavly-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/behavly-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/rules/behavly-io-rules.yml
  title: ''
  type: Spectral
  url: rules/behavly-io-rules.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/vocabulary/behavly-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/behavly-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/behavly-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/conventions/behavly-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/behavly-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/conventions/behavly-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/behavly-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://behavly.io/privacy
- group: auth
  href: https://artifacts.apis.io/behavly-io/scopes/behavly-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/behavly-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/lifecycle/behavly-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/behavly-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/errors/behavly-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/behavly-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/errors/behavly-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/behavly-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/behavly-io/conformance/behavly-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/behavly-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/behavly-io/llms/behavly-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/behavly-io-llms.txt
- group: build
  href: https://artifacts.apis.io/behavly-io/mcp/behavly-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/behavly-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/behavly-io/mcp/behavly-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/behavly-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/behavly-io/well-known/behavly-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/behavly-io-security.txt
- group: agent
  href: https://artifacts.apis.io/behavly-io/well-known/behavly-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/behavly-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/behavly-io/hosts/behavly-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/behavly-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/behavly-io/integrations/behavly-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/behavly-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/behavly-io/vendors/behavly-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/behavly-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/behavly-io/packages/behavly-io-packages.yml
  title: ''
  type: SDKs
  url: packages/behavly-io-packages.yml
- group: build
  href: https://artifacts.apis.io/behavly-io/packages/behavly-io-packages.yml
  title: ''
  type: Packages
  url: packages/behavly-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/behavly-io/authentication/behavly-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/behavly-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/behavly-io/security/behavly-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/behavly-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/behavly-io/security/behavly-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/behavly-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://behavly.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://behavly.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://behavly.io/api/v1/docs
- group: docs
  title: ''
  type: Documentation
  url: https://behavly.io/help-center
- group: start
  title: ''
  type: GettingStarted
  url: https://behavly.io/help-center/getting-started
- group: operate
  title: ''
  type: Support
  url: https://behavly.io/help-center
- group: company
  title: ''
  type: Blog
  url: https://behavly.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://behavly.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://behavly.io/auth/login?mode=signup
- group: start
  title: ''
  type: Login
  url: https://behavly.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://behavly.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://behavly.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://behavly.io/status
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://behavly.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://behavly.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://behavly.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://behavly.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://behavly.io/privacy
created: '2026-12-24'
description: 'Behavly, a product of FoundryX, is an agentic analytics and lifecycle email platform for SaaS teams: one website snippet records what each signed-in user views, clicks and scrolls, Behavly finds behavior patterns, paints heatmaps and writes follow-up emails sent from the customer''s own domain. The Behavly API exposes the same actions as Behavly Agent (campaigns, triggers, contacts and patterns, the Unibox, templates, insights, senders and settings) as POST /api/v1/{action} calls with a bearer API key, and a remote MCP server at https://behavly.io/api/mcp lets Claude, ChatGPT, Cursor and other AI apps work in a workspace over OAuth.'
image: https://behavly.io/opengraph-image.jpg?opengraph-image.26cv8a3lt676e.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at behavly.io over streamable HTTP requiring OAuth.
  name: Behavly MCP Server
  slug: behavly-mcp-server
modified: '2026-12-24'
name: Behavly
nav: Providers
network: true
overview: 'Behavly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Charts API, Contacts & patterns API, Insights & tracking API, and 8 more. Tagged areas include Company, Product Analytics, Email Marketing, Lifecycle Email, and Heatmaps.


  The Behavly catalog on APIs.io includes 1 Spectral governance ruleset.


  Behavly''s developer surface includes authentication, API reference, documentation, getting-started guide, support, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Behavly Plans Pricing
  plan_count: 4
  slug: behavly-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Behavly Rate Limits
  slug: behavly-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Behavly API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: behavly-io-rules
scopes:
- name: Behavly Scopes
  scope_count: 1
  slug: behavly-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.54
      facet: regulatory
      mean: 15.1
      score: 58.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.64
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Behavly Authentication
  slug: behavly-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Behavly Domain Security
  slug: behavly-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Behavly Vulnerability Disclosure
  slug: behavly-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: build-trigger-campaign
  slug: behavly-io-build-trigger-campaign
  url: https://artifacts.apis.io/behavly-io/skills/behavly-io-build-trigger-campaign.md
- name: find-pattern-and-follow-up
  slug: behavly-io-find-pattern-and-follow-up
  url: https://artifacts.apis.io/behavly-io/skills/behavly-io-find-pattern-and-follow-up.md
- name: send-product-events
  slug: behavly-io-send-product-events
  url: https://artifacts.apis.io/behavly-io/skills/behavly-io-send-product-events.md
- name: triage-unibox
  slug: behavly-io-triage-unibox
  url: https://artifacts.apis.io/behavly-io/skills/behavly-io-triage-unibox.md
slug: behavly-io
tags:
- Company
- Product Analytics
- Email Marketing
- Lifecycle Email
- Heatmaps
- Software-as-a-Service
- MCP
- AI Agents
website: https://behavly.io/
---
