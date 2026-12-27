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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: muro Agentic Access
  operation_count: 37
  slug: muro-chat-agentic-access
  summary_line: 37 operations · 20 acting
api_count: 1
apis:
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The AI API from muro — 1 operation(s) for ai.
  name: muro AI API
  slug: muro-chat-ai-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The Automation API from muro — 2 operation(s) for automation.
  name: muro Automation API
  slug: muro-chat-automation-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The Contacts API from muro — 2 operation(s) for contacts.
  name: muro Contacts API
  slug: muro-chat-contacts-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The Conversations API from muro — 3 operation(s) for conversations.
  name: muro Conversations API
  slug: muro-chat-conversations-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The Messages API from muro — 2 operation(s) for messages.
  name: muro Messages API
  slug: muro-chat-messages-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The Meta API from muro — 2 operation(s) for meta.
  name: muro Meta API
  slug: muro-chat-meta-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The Realtime API from muro — 2 operation(s) for realtime.
  name: muro Realtime API
  slug: muro-chat-realtime-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The Saved replies API from muro — 2 operation(s) for saved replies.
  name: muro Saved replies API
  slug: muro-chat-saved-replies-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: The sites a workspace runs, their chat widget settings and install snippets.
  name: muro Sites API
  slug: muro-chat-sites-api
- baseURL: https://muro.chat/api/v1
  baseurl_source: declared
  description: Signed HTTP callbacks for new messages and conversation changes.
  name: muro Webhooks API
  slug: muro-chat-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Muro Chat Webhooks
  slug: muro-chat-webhooks
common:
- group: other
  href: https://artifacts.apis.io/muro-chat/capabilities/muro-chat-capability-edges.yml
  title: muro Business Capability Map
  type: CapabilityMap
  url: capabilities/muro-chat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/muro-chat/agentic-access/muro-chat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/muro-chat-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/muro-chat/plans/muro-chat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/muro-chat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/muro-chat/rules/muro-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/muro-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/muro-chat/json-ld/muro-chat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/muro-chat-context.jsonld
- group: design
  href: https://artifacts.apis.io/muro-chat/vocabulary/muro-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/muro-chat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/muro-chat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/muro-chat/asyncapi/muro-chat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/muro-chat-webhooks.yml
- group: design
  href: https://artifacts.apis.io/muro-chat/data-model/muro-chat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/muro-chat-data-model.yml
- group: design
  href: https://artifacts.apis.io/muro-chat/conventions/muro-chat-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/muro-chat-conventions.yml
- group: design
  href: https://artifacts.apis.io/muro-chat/conventions/muro-chat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/muro-chat-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://muro.chat/security
- group: design
  href: https://artifacts.apis.io/muro-chat/errors/muro-chat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/muro-chat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/muro-chat/conformance/muro-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/muro-chat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/muro-chat/llms/muro-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muro-chat-llms.txt
- group: other
  href: https://artifacts.apis.io/muro-chat/hosts/muro-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muro-chat-hosts.yml
- group: other
  href: https://artifacts.apis.io/muro-chat/vendors/muro-chat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/muro-chat-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://muro.chat/app/settings/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://muro.chat/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://muro.chat/status
- group: auth
  title: ''
  type: Security
  url: https://muro.chat/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muro.chat/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://muro.chat/pricing
- group: start
  title: ''
  type: Login
  url: https://muro.chat/login
- group: docs
  title: ''
  type: Documentation
  url: https://muro.chat/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://muro.chat/changelog
- group: company
  title: ''
  type: Blog
  url: https://muro.chat/blog
- group: docs
  title: ''
  type: APIReference
  url: https://muro.chat/docs/api
- group: auth
  href: https://artifacts.apis.io/muro-chat/authentication/muro-chat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/muro-chat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/muro-chat/security/muro-chat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/muro-chat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/muro-chat/security/muro-chat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/muro-chat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/muro-chat/security/muro-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muro-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muro.chat/
created: '2026-11-18'
description: Muro provides a resellable live chat solution for agencies, allowing them to embed branded chat widgets on client sites, manage multiple client conversations from a single inbox, and bill services through their own plans. The platform offers REST APIs, webhooks, and an MCP for integration, with documentation covering installation, configuration, and usage across various website builders and e‑commerce platforms.
image: https://muro.chat/brand/og-share-card-wide.png
json_schemas:
- name: Conversation
  property_count: 14
  slug: muro-chat-conversation
- name: SiteBatchResult
  property_count: 5
  slug: muro-chat-site-batch-result
- name: SiteInput
  property_count: 4
  slug: muro-chat-site-input
- name: Site
  property_count: 8
  slug: muro-chat-site
- name: SiteSettingsInput
  property_count: 15
  slug: muro-chat-site-settings-input
- name: WebhookEndpoint
  property_count: 9
  slug: muro-chat-webhook-endpoint
jsonld:
- class_count: 17
  name: Muro Chat Context
  property_count: 71
  slug: muro-chat-context
layout: provider
modified: '2026-11-18'
name: muro
nav: Providers
network: true
overview: 'muro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI API, Automation API, Contacts API, and 7 more. Tagged areas include Live Chat, Agency, Resell, and Software-as-a-Service.


  The muro catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  muro''s developer surface includes pricing, documentation, changelog, engineering blog, API reference, authentication, and 27 more developer resources.'
plans:
- name: muro Plans Pricing
  plan_count: 4
  slug: muro-chat-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: muro Rate Limits
  slug: muro-chat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: muro API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 5
  slug: muro-chat-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 32.0
    discoverability: 64.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: muro Authentication
  slug: muro-chat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: muro Domain Security
  slug: muro-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: muro Vulnerability Disclosure
  slug: muro-chat-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: muro Trust Center
  slug: muro-chat-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: api
  slug: muro-chat-api
  url: https://artifacts.apis.io/muro-chat/skills/muro-chat-api.md
slug: muro-chat
tags:
- Live Chat
- Agency
- Resell
- Software-as-a-Service
website: https://muro.chat/
---
