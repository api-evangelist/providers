---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: Mailwarm Agentic Access
  operation_count: 27
  slug: mailwarm-agentic-access
  summary_line: 27 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server, included on every paid plan, that lets MCP clients (Claude, ChatGPT, Cursor) manage warm-up campaigns, schedules, provider weights, content, spam scores and domai
  name: Mailwarm MCP Server
  slug: mailwarm-mcp-server
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: The key's user, team and plan.
  name: Mailwarm Account API
  slug: mailwarm-account-api
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: 'Warm-up campaigns: create, edit, turn on and off.'
  name: Mailwarm Campaigns API
  slug: mailwarm-campaigns-api
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: 'How a campaign sends: SMTP or an email API provider.'
  name: Mailwarm Connection API
  slug: mailwarm-connection-api
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: The team's own warm-up email content and which content a campaign uses.
  name: Mailwarm Content API
  slug: mailwarm-content-api
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: Spam score, DNS (domain) report and DKIM selectors.
  name: Mailwarm Deliverability API
  slug: mailwarm-deliverability-api
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: Which inbox providers a campaign warms up with, in percent.
  name: Mailwarm Inbox providers API
  slug: mailwarm-inbox-providers-api
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: This document.
  name: Mailwarm Meta API
  slug: mailwarm-meta-api
- baseURL: https://app.mailwarm.com/api/v1
  baseurl_source: declared
  description: Emails per day, day by day.
  name: Mailwarm Schedule API
  slug: mailwarm-schedule-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/mailwarm/agentic-access/mailwarm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailwarm-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mailwarm/rate-limits/mailwarm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailwarm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailwarm/plans/mailwarm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailwarm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/rules/mailwarm-rules.yml
  title: ''
  type: Spectral
  url: rules/mailwarm-rules.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/json-ld/mailwarm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailwarm-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailwarm/vocabulary/mailwarm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailwarm-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailwarm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/data-model/mailwarm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailwarm-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/conventions/mailwarm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailwarm-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/conventions/mailwarm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailwarm-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailwarm/scopes/mailwarm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mailwarm-scopes.yml
- group: operate
  href: https://artifacts.apis.io/mailwarm/lifecycle/mailwarm-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mailwarm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/lifecycle/mailwarm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailwarm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/errors/mailwarm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailwarm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailwarm/conformance/mailwarm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailwarm-conformance.yml
- group: other
  href: https://artifacts.apis.io/mailwarm/overlays/mailwarm-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mailwarm-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mailwarm/llms/mailwarm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailwarm-llms.txt
- group: build
  href: https://artifacts.apis.io/mailwarm/mcp/mailwarm-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mailwarm-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mailwarm/mcp/mailwarm-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailwarm-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mailwarm/well-known/mailwarm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailwarm-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailwarm/hosts/mailwarm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mailwarm-hosts.yml
- group: build
  href: https://artifacts.apis.io/mailwarm/integrations/mailwarm-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mailwarm-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mailwarm/vendors/mailwarm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mailwarm-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.mailwarm.com/en/article/how-to-setup-my-smtp-11wx8nw/
- group: docs
  title: ''
  type: Documentation
  url: https://help.mailwarm.com/
- group: auth
  href: https://artifacts.apis.io/mailwarm/authentication/mailwarm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailwarm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailwarm/security/mailwarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailwarm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mailwarm.com
- group: company
  title: ''
  type: Blog
  url: https://www.mailwarm.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailwarm.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.mailwarm.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.mailwarm.com/register?coupon=warm20
- group: start
  title: ''
  type: Login
  url: https://app.mailwarm.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailwarm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailwarm.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailwarmhq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@mailwarm
created: '2026-12-23'
description: Mailwarm is a Y Combinator-backed email warmup tool and service that helps senders keep their emails out of spam. It builds sender reputation through real inbox engagement with a network of mailboxes, tracks live inbox-versus-spam placement, and includes calls with deliverability experts on every plan. Mailwarm publishes a REST API (OpenAPI 3.1 at app.mailwarm.com/api/v1/openapi.json) and a remote MCP server at app.mailwarm.com/mcp, both documented at app.mailwarm.com/developers; its product is a web application at app.mailwarm.com with a help center at help.mailwarm.com.
image: https://www.mailwarm.com/og-img.png
json_schemas:
- name: Account
  property_count: 3
  slug: mailwarm-account
- name: Campaign
  property_count: 10
  slug: mailwarm-campaign
- name: DomainReport
  property_count: 11
  slug: mailwarm-domain-report
- name: ProviderWeights
  property_count: 4
  slug: mailwarm-provider-weights
- name: SchedulePlan
  property_count: 9
  slug: mailwarm-schedule-plan
- name: SpamScore
  property_count: 8
  slug: mailwarm-spam-score
jsonld:
- class_count: 29
  name: Mailwarm Context
  property_count: 84
  slug: mailwarm-context
layout: provider
mcp_servers:
- description: Official remote MCP server run by Mailwarm, included on every paid plan. Clients connect over Streamable HTTP and sign in with OAuth in the browser; it acts on one Mailwarm team with the permissions a
  name: Mailwarm MCP Server
  slug: mailwarm-mcp-server
modified: '2026-12-23'
name: Mailwarm
nav: Providers
network: true
overview: 'Mailwarm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Campaigns API, Connection API, and 6 more. Tagged areas include Company, Email, Email Deliverability, Email Warm-up, and Sender Reputation.


  The Mailwarm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mailwarm''s developer surface includes getting-started guide, documentation, authentication, engineering blog, pricing, support, signup flow, and 30 more developer resources.'
plans:
- name: Mailwarm Plans Pricing
  plan_count: 4
  slug: mailwarm-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 6
  name: Mailwarm Rate Limits
  slug: mailwarm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Mailwarm API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 11
  slug: mailwarm-rules
scopes:
- name: Mailwarm Scopes
  scope_count: 3
  slug: mailwarm-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 77.5
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mailwarm Authentication
  slug: mailwarm-authentication
  summary_line: http/oauth2 (MCP connections only) · 2 schemes
- kind: domain-security
  name: Mailwarm Domain Security
  slug: mailwarm-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: diagnose-deliverability
  slug: mailwarm-diagnose-deliverability
  url: https://artifacts.apis.io/mailwarm/skills/mailwarm-diagnose-deliverability.md
- name: manage-warmup-content
  slug: mailwarm-manage-warmup-content
  url: https://artifacts.apis.io/mailwarm/skills/mailwarm-manage-warmup-content.md
- name: tune-schedule-and-provider-mix
  slug: mailwarm-tune-schedule-and-provider-mix
  url: https://artifacts.apis.io/mailwarm/skills/mailwarm-tune-schedule-and-provider-mix.md
- name: warm-up-new-mailbox
  slug: mailwarm-warm-up-new-mailbox
  url: https://artifacts.apis.io/mailwarm/skills/mailwarm-warm-up-new-mailbox.md
slug: mailwarm
tags:
- Company
- Email
- Email Deliverability
- Email Warm-up
- Sender Reputation
- Spam Prevention
- Y Combinator
website: https://www.mailwarm.com
---
