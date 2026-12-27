---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 64.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 184
  human_in_the_loop: 9
  name: Hypamoon Agentic Access
  operation_count: 317
  slug: hypamoon-com-agentic-access
  summary_line: 317 operations · 184 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'For agencies that build for clients: client projects, access requests, owner invitations, who pays, budgets, usage, invoice lines and activity per client, and payment links and subscriptions on your o'
  name: Hypamoon Agencies API
  slug: hypamoon-com-agencies-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Agents that keep working for your project: a trigger, instructions in plain language, a small set of actions on Hypamoon, and limits. Actions that involve money or have an outside effect wait for the '
  name: Hypamoon Agents API
  slug: hypamoon-com-agents-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Server code on your site: /api on the same address runs your code, isolated, with allowed hosts, secrets from the vault, the project''s data and schedules.'
  name: Hypamoon Apps API
  slug: hypamoon-com-apps-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: The voice AI that answers your calls. One per project.
  name: Hypamoon Assistant API
  slug: hypamoon-com-assistant-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'The prepaid balance: every SMS, call minute and number is deducted from it, and AI usage (chat replies, agents, the portal assistant) is billed per use. Top up in the portal.'
  name: Hypamoon Billing API
  slug: hypamoon-com-billing-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'What happens when your number is called: ring your team, read out a text, hand over to the assistant.'
  name: Hypamoon Call plans API
  slug: hypamoon-com-call-plans-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: Your calls, inbound and outbound, with transcript and summary. Your assistant can also call one person who expects it, like a customer with an appointment.
  name: Hypamoon Calls API
  slug: hypamoon-com-calls-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Text chat with the same assistant that answers your phone: same instructions, languages, opening hours and website. For a chat in your app or website, called from your backend.'
  name: Hypamoon Chat API
  slug: hypamoon-com-chat-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'A chat window on your website without your own backend: one script tag with a public chat token. Manage tokens with your API key (/chat-tokens); the widget itself calls the /public routes from the vis'
  name: Hypamoon Chat widget API
  slug: hypamoon-com-chat-widget-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'A full app or server on a site: an image of your own, or Node or Python source that we build. Every path of the site goes to it.'
  name: Hypamoon Containers API
  slug: hypamoon-com-containers-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'The data layer of a project: collections of JSON documents that your agent shapes itself. A contact form on your site, sign-ups, reservations, or facts for the assistant. Free, including in test mode.'
  name: Hypamoon Data API
  slug: hypamoon-com-data-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Your own domain for a site: connect a domain the user owns (nameservers, with existing records copied), or register a new one. DNS records are managed here.'
  name: Hypamoon Domains API
  slug: hypamoon-com-domains-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Email from the project''s own domain (an extra module the owner turns on in the portal): sending domains with their DNS records, emails with cc, bcc and attachments, and batches of separate emails, onl'
  name: Hypamoon Email API
  slug: hypamoon-com-email-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'One file of server code on its own address, without a site around it: a webhook receiver, a small API, a link between two systems, a nightly job. A function runs like an app: the same limits, vault, s'
  name: Hypamoon Functions API
  slug: hypamoon-com-functions-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'A marketplace in an app: sellers with their own products, one checkout over several sellers, commission for the holder, and payouts through the holder''s own Stripe account. Rules per country decide wh'
  name: Hypamoon Marketplaces API
  slug: hypamoon-com-marketplaces-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: The Model Context Protocol server, for agents and AI tools.
  name: Hypamoon MCP API
  slug: hypamoon-com-mcp-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'The project''s media library: photos and files the user uploads once (in the portal or with an upload page), private until you put them on a site with media in POST /sites or PUT /sites/{id}. No bytes '
  name: Hypamoon Media API
  slug: hypamoon-com-media-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Transactional SMS to mobile numbers: order confirmations, shipping updates, reminders. Not for marketing.'
  name: Hypamoon Messages API
  slug: hypamoon-com-messages-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: About the API itself.
  name: Hypamoon Meta API
  slug: hypamoon-com-meta-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: Search for, order and list phone numbers.
  name: Hypamoon Numbers API
  slug: hypamoon-com-numbers-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: The project behind the key and its company details.
  name: Hypamoon Project API
  slug: hypamoon-com-project-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Static sites at https://<slug>.hypamoon.app: send the files, and the site is live. Free, including in test mode. Pair it with a number and the assistant, or the chat widget. A password or an unlisted '
  name: Hypamoon Sites API
  slug: hypamoon-com-sites-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Build and test without a real number or real costs: a test key (hm_test_) works on a test project with test numbers and simulated calls.'
  name: Hypamoon Test mode API
  slug: hypamoon-com-test-mode-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: Receive an event for every call, signed with Hypamoon-Signature.
  name: Hypamoon Webhooks API
  slug: hypamoon-com-webhooks-api
- baseURL: https://api.hypamoon.com/api/v1
  baseurl_source: declared
  description: 'Data behind the WordPress login, without passwords: the Hypamoon Connect plugin sends an inventory, the user chooses what moves (in the chat, the portal or the plugin), and the plugin sends only that '
  name: Hypamoon Word Press API
  slug: hypamoon-com-wordpress-api
artifact_total: 45
asyncapis:
- description: ''
  name: Hypamoon Com Webhooks
  slug: hypamoon-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hypamoon-com/capabilities/hypamoon-com-capability-edges.yml
  title: Hypamoon Business Capability Map
  type: CapabilityMap
  url: capabilities/hypamoon-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hypamoon-com/agentic-access/hypamoon-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hypamoon-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hypamoon-com/rate-limits/hypamoon-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hypamoon-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hypamoon-com/plans/hypamoon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypamoon-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/rules/hypamoon-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hypamoon-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/json-ld/hypamoon-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hypamoon-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hypamoon-com/vocabulary/hypamoon-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hypamoon-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hypamoon-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/asyncapi/hypamoon-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hypamoon-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/data-model/hypamoon-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hypamoon-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/conventions/hypamoon-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hypamoon-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/conventions/hypamoon-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hypamoon-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/authentication/hypamoon-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypamoon-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/errors/hypamoon-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hypamoon-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hypamoon-com/conformance/hypamoon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypamoon-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hypamoon-com/llms/hypamoon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypamoon-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/well-known/hypamoon-com-tidemark-run-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypamoon-com-tidemark-run-security.txt
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/well-known/hypamoon-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypamoon-com-security.txt
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/well-known/hypamoon-com-ostrey-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypamoon-com-ostrey-security.txt
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/well-known/hypamoon-com-mosswick-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypamoon-com-mosswick-security.txt
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/well-known/hypamoon-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypamoon-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/well-known/hypamoon-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypamoon-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hypamoon-com/well-known/hypamoon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypamoon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypamoon-com/hosts/hypamoon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypamoon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypamoon-com/vendors/hypamoon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypamoon-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypamoon.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hypamoon.com
- group: auth
  title: ''
  type: Security
  url: https://hypamoon.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypamoon.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://hypamoon.com/press
- group: start
  title: ''
  type: Login
  url: https://app.hypamoon.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://hypamoon.com/docs/reference
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/scopes/hypamoon-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hypamoon-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/security/hypamoon-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hypamoon-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hypamoon-com/security/hypamoon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypamoon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypamoon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hypamoon.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://hypamoon.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://hypamoon.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://hypamoon.com/trust
created: '2026-11-11'
description: Hypamoon provides a flexible, AI‑enhanced platform that lets teams build and run collaborative applications without writing code. Users can create custom sites, apps, agents, and data workflows that integrate with popular AI assistants like Claude, ChatGPT, and Copilot. The service includes built‑in payment processing, communications tools, domain management, and knowledge‑base features, all accessible through a unified interface. Hypamoon aims to streamline digital workspaces, enabling rapid deployment of low‑code solutions for businesses of any size.
image: https://hypamoon.com/img/og-where-ai-lives.jpg
json_schemas:
- name: Advice
  property_count: 18
  slug: hypamoon-com-advice
- name: CallPlan
  property_count: 2
  slug: hypamoon-com-call-plan
- name: CallTimeline
  property_count: 5
  slug: hypamoon-com-call-timeline
- name: Collection
  property_count: 15
  slug: hypamoon-com-collection
- name: Project
  property_count: 11
  slug: hypamoon-com-project
- name: SiteUpdate
  property_count: 11
  slug: hypamoon-com-site-update
jsonld:
- class_count: 120
  name: Hypamoon Com Context
  property_count: 312
  slug: hypamoon-com-context
layout: provider
modified: '2026-11-11'
name: Hypamoon
nav: Providers
network: true
overview: 'Hypamoon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Agencies API, Agents API, Apps API, and 22 more. Tagged areas include Artificial Intelligence, Collaboration, Productivity, Platform, and Low-Code.


  The Hypamoon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hypamoon''s developer surface includes authentication, API reference, documentation, pricing, getting-started guide, support, and 34 more developer resources.'
plans:
- name: Hypamoon Plans Pricing
  plan_count: 6
  slug: hypamoon-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: Hypamoon Rate Limits
  slug: hypamoon-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Hypamoon API Rules
  rule_count: 75
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 16
  slug: hypamoon-com-rules
scopes:
- name: Hypamoon Scopes
  scope_count: 18
  slug: hypamoon-com-scopes
  summary_line: 18 scopes · authorizationCode
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.35
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 77.2
    developer_ergonomics: 45.9
    discoverability: 85.7
    operational_transparency: 59.5
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hypamoon-com/hypamoon-com-2026-12-08T215608.png
security:
- kind: authentication
  name: Hypamoon Authentication
  slug: hypamoon-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hypamoon Domain Security
  slug: hypamoon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hypamoon Vulnerability Disclosure
  slug: hypamoon-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: hypamoon-com-create-document
  slug: hypamoon-com-create-document
  url: https://artifacts.apis.io/hypamoon-com/skills/hypamoon-com-create-document.md
- name: hypamoon-com-deploy-and-monitor-function
  slug: hypamoon-com-deploy-and-monitor-function
  url: https://artifacts.apis.io/hypamoon-com/skills/hypamoon-com-deploy-and-monitor-function.md
- name: hypamoon-com-invite-and-onboard-seller
  slug: hypamoon-com-invite-and-onboard-seller
  url: https://artifacts.apis.io/hypamoon-com/skills/hypamoon-com-invite-and-onboard-seller.md
- name: hypamoon-com-order-number
  slug: hypamoon-com-order-number
  url: https://artifacts.apis.io/hypamoon-com/skills/hypamoon-com-order-number.md
slug: hypamoon-com
tags:
- Artificial Intelligence
- Collaboration
- Productivity
- Platform
- Low-Code
website: https://hypamoon.com/
---
