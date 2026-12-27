---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 165
  human_in_the_loop: 9
  name: Neuron Agentic Access
  operation_count: 247
  slug: neuron-ng-agentic-access
  summary_line: 247 operations · 165 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Organization-level API (account token auth — nrn_acc_)
  name: Neuron Account API
  slug: neuron-ng-account-api-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Human-in-the-loop approvals — request approve/reject over WhatsApp, get the decision back via a pluggable callback scheme
  name: Neuron Approvals API
  slug: neuron-ng-approvals-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Activity audit log
  name: Neuron Audit API
  slug: neuron-ng-audit-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Registration, login, tokens, invitations
  name: Neuron Auth API
  slug: neuron-ng-auth-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Subscription and billing management
  name: Neuron Billing API
  slug: neuron-ng-billing-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Blog posts, comments, and tags
  name: Neuron Blog API
  slug: neuron-ng-blog-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: External integration API (API key auth)
  name: Neuron Bot API
  slug: neuron-ng-bot-api-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: AI-powered bot creation and update wizard
  name: Neuron Bot Setup API
  slug: neuron-ng-bot-setup-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Bot CRUD, analytics, knowledge base & API key management
  name: Neuron Bots API
  slug: neuron-ng-bots-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Toggle built-in bot tools
  name: Neuron Builtin Tools API
  slug: neuron-ng-builtin-tools-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: WhatsApp channels, sessions, QR pairing
  name: Neuron Channels API
  slug: neuron-ng-channels-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: List, monitor, and manage conversations
  name: Neuron Conversations API
  slug: neuron-ng-conversations-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Server health check
  name: Neuron Health API
  slug: neuron-ng-health-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Knowledge base CRUD, entries, uploads, search
  name: Neuron Knowledge Bases API
  slug: neuron-ng-knowledge-bases-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Lead generation — capture leads from CSV/text/document/web/social/tool/stream sources into a deduped pool, run/schedule sources, convert to contacts. Live ingestion via the Bot API.
  name: Neuron Leads API
  slug: neuron-ng-leads-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Org settings, members, invitations
  name: Neuron Organizations API
  slug: neuron-ng-organizations-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Voice studio — distill a reusable voice (voiceProfile + exemplars) from a Collection of mined content, generate content in that voice, and apply the voice to a bot's persona.
  name: Neuron Personas API
  slug: neuron-ng-personas-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Community pool — share and install templates
  name: Neuron Pool API
  slug: neuron-ng-pool-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Bot self-learning reflections
  name: Neuron Reflections API
  slug: neuron-ng-reflections-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Schedule messages for future delivery, update, and cancel
  name: Neuron Scheduled Messages API
  slug: neuron-ng-scheduled-messages-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Post to connected social accounts by (platform, handle). Org-scoped — use an account token (nrn_acc_); bot API keys are accepted but legacy for this API.
  name: Neuron Social API
  slug: neuron-ng-social-api-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Scheduled, goal-directed autonomous bot tasks — a natural-language instruction run on a schedule (cron/interval/once/manual) via an agentic tool-loop, with run history and AI drafting
  name: Neuron Tasks API
  slug: neuron-ng-tasks-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: HTTP API, webhook, and MCP tool integrations
  name: Neuron Tools API
  slug: neuron-ng-tools-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Inbound and outbound webhook configuration
  name: Neuron Webhooks API
  slug: neuron-ng-webhooks-api
- baseURL: https://api.neuron.ng/api/v1
  baseurl_source: declared
  description: Direct WhatsApp operations — reactions, messaging, groups, polls, profile, privacy (Baileys channels)
  name: Neuron WhatsApp Actions API
  slug: neuron-ng-whatsapp-actions-api
artifact_total: 38
asyncapis:
- description: ''
  name: Neuron Ng Webhooks
  slug: neuron-ng-webhooks
common:
- group: other
  href: https://artifacts.apis.io/neuron-ng/capabilities/neuron-ng-capability-edges.yml
  title: Neuron Business Capability Map
  type: CapabilityMap
  url: capabilities/neuron-ng-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/neuron-ng/agentic-access/neuron-ng-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neuron-ng-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/neuron-ng/plans/neuron-ng-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuron-ng-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/rules/neuron-ng-rules.yml
  title: ''
  type: Spectral
  url: rules/neuron-ng-rules.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/json-ld/neuron-ng-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neuron-ng-context.jsonld
- group: design
  href: https://artifacts.apis.io/neuron-ng/vocabulary/neuron-ng-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neuron-ng-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/asyncapi/neuron-ng-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/neuron-ng-webhooks.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/data-model/neuron-ng-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neuron-ng-data-model.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/conventions/neuron-ng-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/neuron-ng-conventions.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/conventions/neuron-ng-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neuron-ng-conventions.yml
- group: auth
  href: https://artifacts.apis.io/neuron-ng/authentication/neuron-ng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuron-ng-authentication.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/errors/neuron-ng-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neuron-ng-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neuron-ng/conformance/neuron-ng-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neuron-ng-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neuron-ng/llms/neuron-ng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuron-ng-llms.txt
- group: other
  href: https://artifacts.apis.io/neuron-ng/hosts/neuron-ng-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuron-ng-hosts.yml
- group: other
  href: https://artifacts.apis.io/neuron-ng/vendors/neuron-ng-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuron-ng-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuron.ng/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuron.ng/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://neuron.ng/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://neuron.ng/docs
- group: company
  title: ''
  type: Blog
  url: https://neuron.ng/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://neuron.ng/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://api.neuron.ng/api/docs
- group: auth
  href: https://artifacts.apis.io/neuron-ng/security/neuron-ng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuron-ng-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuron.ng/
created: '2026-11-19'
description: Neuron is an AI‑powered WhatsApp marketing and automation platform. It lets businesses build AI chatbots, automate conversations with a visual Flows engine, send scheduled and paced broadcasts, run a WhatsApp creator‑ad marketplace, create videos in a browser studio, and integrate via a REST API and MCP server. Free plans start without a credit card, with paid tiers offering higher limits and premium AI models.
image: https://neuron.ng/og-square.png
json_schemas:
- name: AdRequest
  property_count: 20
  slug: neuron-ng-ad-request
- name: BlogPost
  property_count: 18
  slug: neuron-ng-blog-post
- name: BotTask
  property_count: 17
  slug: neuron-ng-bot-task
- name: Lead
  property_count: 20
  slug: neuron-ng-lead
- name: LeadSource
  property_count: 15
  slug: neuron-ng-lead-source
- name: Persona
  property_count: 12
  slug: neuron-ng-persona
jsonld:
- class_count: 29
  name: Neuron Ng Context
  property_count: 121
  slug: neuron-ng-context
layout: provider
modified: '2026-11-19'
name: Neuron
nav: Providers
network: true
overview: 'Neuron publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Approvals API, Audit API, and 22 more. Tagged areas include Company, WhatsApp, Marketing, Automation, and Artificial Intelligence.


  The Neuron catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Neuron''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: Neuron Plans Pricing
  plan_count: 5
  slug: neuron-ng-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Neuron API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 8
  slug: neuron-ng-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Neuron Authentication
  slug: neuron-ng-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Neuron Domain Security
  slug: neuron-ng-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuron-ng
tags:
- Company
- WhatsApp
- Marketing
- Automation
- Artificial Intelligence
website: https://neuron.ng/
---
