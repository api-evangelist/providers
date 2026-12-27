---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 145
  human_in_the_loop: 6
  name: Bolt Claw Agentic Access
  operation_count: 239
  slug: boltclaw-ai-agentic-access
  summary_line: 239 operations · 145 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) that lets an AI assistant manage pages, posts, inbox, automations, leads and referral programs with OAuth sign-in or an API key; a listed-app edi
  name: Bolt Claw MCP Server
  slug: boltclaw-mcp-server
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Device sign-in, approvals, and a key acting on itself.
  name: Bolt Claw Agents API
  slug: boltclaw-ai-agents-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: The workspace's API keys, and what each may do.
  name: Bolt Claw API keys API
  slug: boltclaw-ai-api-keys-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Comment-to-DM rules that reply to people and capture leads.
  name: Bolt Claw Automations API
  slug: boltclaw-ai-automations-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Threads people start from a page, and the messages in them.
  name: Bolt Claw Conversations API
  slug: boltclaw-ai-conversations-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Comments, mentions and direct messages from every connected account.
  name: Bolt Claw Inbox API
  slug: boltclaw-ai-inbox-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Contact details people chose to give.
  name: Bolt Claw Leads API
  slug: boltclaw-ai-leads-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: The links on a page, in display order.
  name: Bolt Claw Links API
  slug: boltclaw-ai-links-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: What assistants did here, and what everybody did here.
  name: Bolt Claw Logs API
  slug: boltclaw-ai-logs-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Images and videos for posts, uploaded in two steps.
  name: Bolt Claw Media API
  slug: boltclaw-ai-media-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Your key and its workspace.
  name: Bolt Claw Meta API
  slug: boltclaw-ai-meta-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Link-in-bio pages, served at boltclaw.ai/{slug}.
  name: Bolt Claw Pages API
  slug: boltclaw-ai-pages-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Posts to one or more connected accounts, now, scheduled, or as drafts.
  name: Bolt Claw Posts API
  slug: boltclaw-ai-posts-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Referral programs, partners, conversions, commissions and payouts.
  name: Bolt Claw Referrals API
  slug: boltclaw-ai-referrals-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: Connected network accounts. Connecting one happens in the dashboard.
  name: Bolt Claw Social accounts API
  slug: boltclaw-ai-social-accounts-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: The organisation's plan, allowances and platform charges.
  name: Bolt Claw Usage API
  slug: boltclaw-ai-usage-api
- baseURL: https://api.boltclaw.ai/v1
  baseurl_source: declared
  description: The endpoints registered to receive events. Read only here.
  name: Bolt Claw Webhooks API
  slug: boltclaw-ai-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Boltclaw Ai Webhooks
  slug: boltclaw-ai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/boltclaw-ai/integrations/boltclaw-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/boltclaw-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/boltclaw-ai/agentic-access/boltclaw-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boltclaw-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/boltclaw-ai/rate-limits/boltclaw-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boltclaw-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boltclaw-ai/plans/boltclaw-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boltclaw-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/rules/boltclaw-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/boltclaw-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/json-ld/boltclaw-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boltclaw-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/vocabulary/boltclaw-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boltclaw-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/boltclaw-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/asyncapi/boltclaw-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/boltclaw-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/data-model/boltclaw-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boltclaw-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/boltclaw-ai/cli/boltclaw-ai-cli.yml
  title: ''
  type: CLI
  url: cli/boltclaw-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/boltclaw-ai/changelog/boltclaw-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/boltclaw-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/conventions/boltclaw-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/boltclaw-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/conventions/boltclaw-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boltclaw-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/boltclaw-ai/sandbox/boltclaw-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/boltclaw-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/boltclaw-ai/scopes/boltclaw-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/boltclaw-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://boltclaw.ai/docs/versioning
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/lifecycle/boltclaw-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boltclaw-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/errors/boltclaw-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/boltclaw-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/errors/boltclaw-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boltclaw-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boltclaw-ai/conformance/boltclaw-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boltclaw-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boltclaw-ai/llms/boltclaw-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boltclaw-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/boltclaw-ai/a2a/boltclaw-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/boltclaw-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/boltclaw-ai/well-known/boltclaw-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boltclaw-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/boltclaw-ai/hosts/boltclaw-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/boltclaw-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/boltclaw-ai/vendors/boltclaw-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/boltclaw-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/boltclaw-ai/packages/boltclaw-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/boltclaw-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/boltclaw-ai/packages/boltclaw-ai-packages.yml
  title: ''
  type: Packages
  url: packages/boltclaw-ai-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://boltclaw.ai/docs/referral-setup
- group: auth
  href: https://artifacts.apis.io/boltclaw-ai/authentication/boltclaw-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boltclaw-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/boltclaw-ai/security/boltclaw-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boltclaw-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boltclaw.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://boltclaw.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://boltclaw.ai/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://boltclaw.ai/settings/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://boltclaw.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://boltclaw.ai/support
- group: company
  title: ''
  type: Blog
  url: https://boltclaw.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SparkleOfficial
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/SparkleOfficial/boltclaw-agent-kit
- group: start
  title: ''
  type: SignUp
  url: https://boltclaw.ai/auth/signin
- group: start
  title: ''
  type: Login
  url: https://boltclaw.ai/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boltclaw.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boltclaw.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://boltclaw.ai/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boltclaw.ai/
created: '2026-12-24'
description: 'Bolt Claw is a social media manager and link-in-bio service: creators and teams get pages at boltclaw.ai/<slug>, connect Instagram, Facebook, Threads, Bluesky, X, TikTok, LinkedIn, YouTube and Pinterest, schedule and publish posts, answer comments and DMs from one inbox, run comment-to-DM automations that capture leads, and run referral and affiliate programs with partner links, commissions and payouts. Everything the dashboard does is exposed through a versioned REST API, signed webhooks, a CLI and a hosted MCP server.'
image: https://boltclaw.ai/og/home.png
json_schemas:
- name: ConversionCreate
  property_count: 12
  slug: boltclaw-ai-conversion-create
- name: Conversion
  property_count: 20
  slug: boltclaw-ai-conversion
- name: Grant
  property_count: 33
  slug: boltclaw-ai-grant
- name: Program
  property_count: 60
  slug: boltclaw-ai-program
- name: ProgramSummary
  property_count: 14
  slug: boltclaw-ai-program-summary
- name: ReferrerPanelView
  property_count: 20
  slug: boltclaw-ai-referrer-panel-view
jsonld:
- class_count: 120
  name: Boltclaw Ai Context
  property_count: 279
  slug: boltclaw-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.boltclaw.ai over streamable HTTP requiring OAuth; 74 tools listed.
  name: Bolt Claw MCP server
  slug: bolt-claw-mcp-server
modified: '2026-12-24'
name: Bolt Claw
nav: Providers
network: true
overview: 'Bolt Claw publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agents API, API keys API, Automations API, and 14 more. Tagged areas include Social Media, Social Media Scheduling, Link-in-bio, Referral Programs, and Affiliate Marketing.


  The Bolt Claw catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bolt Claw''s developer surface includes CLI, changelog, sandbox, getting-started guide, authentication, documentation, API reference, and 39 more developer resources.'
plans:
- name: Bolt Claw Plans Pricing
  plan_count: 1
  slug: boltclaw-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 7
  name: Bolt Claw Rate Limits
  slug: boltclaw-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bolt Claw API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 7
  slug: boltclaw-ai-rules
scopes:
- name: Bolt Claw Scopes
  scope_count: 22
  slug: boltclaw-ai-scopes
  summary_line: 22 scopes
score:
  band: exemplar
  composite: 80.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 69.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.27
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 84.4
    developer_ergonomics: 86.0
    discoverability: 85.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Bolt Claw Authentication
  slug: boltclaw-ai-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Bolt Claw Domain Security
  slug: boltclaw-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: boltclaw-ai-report-referral-conversions
  slug: boltclaw-ai-report-referral-conversions
  url: https://artifacts.apis.io/boltclaw-ai/skills/boltclaw-ai-report-referral-conversions.md
- name: boltclaw-ai-schedule-social-post
  slug: boltclaw-ai-schedule-social-post
  url: https://artifacts.apis.io/boltclaw-ai/skills/boltclaw-ai-schedule-social-post.md
- name: boltclaw-ai-work-social-inbox
  slug: boltclaw-ai-work-social-inbox
  url: https://artifacts.apis.io/boltclaw-ai/skills/boltclaw-ai-work-social-inbox.md
slug: boltclaw-ai
tags:
- Social Media
- Social Media Scheduling
- Link-in-bio
- Referral Programs
- Affiliate Marketing
- Marketing Automation
- MCP
- Company
website: https://boltclaw.ai/
---
