---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: SMSHub Agentic Access
  operation_count: 39
  slug: smshub-dev-agentic-access
  summary_line: 39 operations · 21 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Alerts API from SMSHub, for alerts.
  name: SMSHub Alerts API
  slug: smshub-dev-alerts-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Blocked API from SMSHub, for blocked.
  name: SMSHub Blocked API
  slug: smshub-dev-blocked-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Conversations API from SMSHub, for conversations.
  name: SMSHub Conversations API
  slug: smshub-dev-conversations-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Credits API from SMSHub, for credits.
  name: SMSHub Credits API
  slug: smshub-dev-credits-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Groups API from SMSHub, for groups.
  name: SMSHub Groups API
  slug: smshub-dev-groups-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Invites API from SMSHub, for invites.
  name: SMSHub Invites API
  slug: smshub-dev-invites-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Lines API from SMSHub, for lines.
  name: SMSHub Lines API
  slug: smshub-dev-lines-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Messages API from SMSHub, for messages.
  name: SMSHub Messages API
  slug: smshub-dev-messages-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Numbers API from SMSHub, for numbers.
  name: SMSHub Numbers API
  slug: smshub-dev-numbers-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Redeem API from SMSHub, for redeem.
  name: SMSHub Redeem API
  slug: smshub-dev-redeem-api
- baseURL: https://smshub.dev
  baseurl_source: declared
  description: The Webhooks API from SMSHub, for webhooks.
  name: SMSHub Webhooks API
  slug: smshub-dev-webhooks-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/smshub-dev/agentic-access/smshub-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smshub-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/smshub-dev/plans/smshub-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smshub-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smshub-dev/rules/smshub-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/smshub-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/smshub-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/smshub-dev/cli/smshub-dev-cli.yml
  title: ''
  type: CLI
  url: cli/smshub-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/smshub-dev/conventions/smshub-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smshub-dev-conventions.yml
- group: operate
  href: https://artifacts.apis.io/smshub-dev/lifecycle/smshub-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/smshub-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smshub-dev/lifecycle/smshub-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smshub-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smshub-dev/errors/smshub-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/smshub-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/smshub-dev/errors/smshub-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smshub-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smshub-dev/conformance/smshub-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smshub-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/smshub-dev/overlays/smshub-dev-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smshub-dev-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/smshub-dev/mcp/smshub-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/smshub-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/smshub-dev/mcp/smshub-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smshub-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/smshub-dev/hosts/smshub-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smshub-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/smshub-dev/integrations/smshub-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smshub-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/smshub-dev/packages/smshub-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/smshub-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/smshub-dev/packages/smshub-dev-packages.yml
  title: ''
  type: Packages
  url: packages/smshub-dev-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://smshub.dev/settings/webhooks
- group: auth
  href: https://artifacts.apis.io/smshub-dev/authentication/smshub-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smshub-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/smshub-dev/security/smshub-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smshub-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smshub.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://smshub.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://smshub.dev/docs/api
- group: company
  title: ''
  type: Blog
  url: https://smshub.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/profullstack
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/profullstack/smshub
- group: start
  title: ''
  type: SignUp
  url: https://smshub.dev/register
- group: start
  title: ''
  type: Login
  url: https://smshub.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smshub.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smshub.dev/privacy
created: '2026-12-24'
description: SMSHub is a multi-platform, real-time SMS messaging platform from profullstack with a unified inbox, bring-your-own-provider support for Twilio and Telnyx, and an API-first architecture. Developers and AI agents can rent phone numbers, send and read texts and verification codes, and receive message.received webhooks through its REST API, the smshub-cli command line tool and an MCP server, alongside web, PWA, iOS, Android and desktop clients.
image: https://raw.githubusercontent.com/profullstack/smshub/master/public/banner.png
layout: provider
mcp_servers:
- description: Official SMSHub MCP server (serverInfo name "smshub") for renting US numbers, reading inbound SMS and one-time codes, sending texts, managing groups, blocked numbers, alerts, webhooks and line contact
  name: SMSHub MCP Server
  slug: smshub
modified: '2026-12-24'
name: SMSHub
nav: Providers
network: true
overview: 'SMSHub publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Alerts API, Blocked API, Conversations API, and 8 more. Tagged areas include Company, SMS, Messaging, Phone Numbers, and Verification Codes.


  The SMSHub catalog on APIs.io includes 1 Spectral governance ruleset.


  SMSHub''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, signup flow, and 25 more developer resources.'
plans:
- name: SMSHub Plans Pricing
  plan_count: 2
  slug: smshub-dev-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: SMSHub Rate Limits
  slug: smshub-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SMSHub API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: smshub-dev-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 20.4
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.49
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 49.1
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SMSHub Authentication
  slug: smshub-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SMSHub Domain Security
  slug: smshub-dev-domain-security
  summary_line: DMARC
skill_count: 4
skills:
- name: alert-a-human
  slug: smshub-dev-alert-a-human
  url: https://artifacts.apis.io/smshub-dev/skills/smshub-dev-alert-a-human.md
- name: receive-a-verification-code
  slug: smshub-dev-receive-a-verification-code
  url: https://artifacts.apis.io/smshub-dev/skills/smshub-dev-receive-a-verification-code.md
- name: register-a-webhook
  slug: smshub-dev-register-a-webhook
  url: https://artifacts.apis.io/smshub-dev/skills/smshub-dev-register-a-webhook.md
- name: send-texts
  slug: smshub-dev-send-texts
  url: https://artifacts.apis.io/smshub-dev/skills/smshub-dev-send-texts.md
slug: smshub-dev
tags:
- Company
- SMS
- Messaging
- Phone Numbers
- Verification Codes
- Twilio
- Telnyx
- Webhook
- AI Agents
- MCP
website: https://smshub.dev/
---
