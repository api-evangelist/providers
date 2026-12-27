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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.icallagent.com/api/public/v1/
  baseurl_source: declared
  description: The agents API from iCallAgent Public API — 1 operation(s) for agents.
  name: iCallAgent Public API Agents API
  slug: icallagent-public-api-agents-api
- baseURL: https://api.icallagent.com/api/public/v1/
  baseurl_source: declared
  description: The campaigns API from iCallAgent Public API — 1 operation(s) for campaigns.
  name: iCallAgent Public API Campaigns API
  slug: icallagent-public-api-campaigns-api
- baseURL: https://api.icallagent.com/api/public/v1/
  baseurl_source: declared
  description: The contacts API from iCallAgent Public API — 1 operation(s) for contacts.
  name: iCallAgent Public API Contacts API
  slug: icallagent-public-api-contacts-api
- baseURL: https://api.icallagent.com/api/public/v1/
  baseurl_source: declared
  description: The phone-numbers API from iCallAgent Public API — 1 operation(s) for phone-numbers.
  name: iCallAgent Public API Phone Numbers API
  slug: icallagent-public-api-phone-numbers-api
- baseURL: https://api.icallagent.com/api/public/v1/
  baseurl_source: declared
  description: The webhooks API from iCallAgent Public API — 2 operation(s) for webhooks.
  name: iCallAgent Public API Webhooks API
  slug: icallagent-public-api-webhooks-api
artifact_total: 16
asyncapis:
- description: ''
  name: Icallagent Public Api Webhooks
  slug: icallagent-public-api-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/icallagent-public-api/plans/icallagent-public-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icallagent-public-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/icallagent-public-api/rate-limits/icallagent-public-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/icallagent-public-api-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/icallagent-public-api/capabilities/icallagent-public-api-capability-edges.yml
  title: iCallAgent Public API Business Capability Map
  type: CapabilityMap
  url: capabilities/icallagent-public-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/icallagent-public-api/mcp/icallagent-public-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/icallagent-public-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/icallagent-public-api/overlays/icallagent-public-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/icallagent-public-api-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/icallagent-public-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://icallagent.com
- group: auth
  href: https://artifacts.apis.io/icallagent-public-api/security/icallagent-public-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icallagent-public-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/icallagent-public-api/scopes/icallagent-public-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/icallagent-public-api-scopes.yml
- group: auth
  href: https://artifacts.apis.io/icallagent-public-api/authentication/icallagent-public-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/icallagent-public-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/icallagent-public-api/llms/icallagent-public-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icallagent-public-api-llms.txt
- group: build
  href: https://artifacts.apis.io/icallagent-public-api/packages/icallagent-public-api-packages.yml
  title: ''
  type: Packages
  url: packages/icallagent-public-api-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.icallagent.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://icallagent.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://icallagent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://icallagent.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://icallagent.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.icallagent.com
- group: commercial
  href: https://artifacts.apis.io/icallagent-public-api/terms/icallagent-public-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/icallagent-public-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/icallagent-public-api/privacy/icallagent-public-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/icallagent-public-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/icallagent-public-api/eligibility/icallagent-public-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/icallagent-public-api-eligibility.yml
created: '2026-09-15'
description: 'Partner REST API for iCallAgent, a platform for building and operating AI voice agents that hold real-time phone/web conversations via an ASR-LLM-TTS pipeline. The API lets third-party apps act on a user''s workspace: managing agents, outbound campaigns, contacts, phone numbers, and webhooks.'
finops:
- has_sources: true
  method: derived
  name: iCallAgent Public API Finops
  primary_unit: base fee
  service_category: ''
  slug: icallagent-public-api-finops
  template: false
layout: provider
mcp_servers:
- description: iCallAgent operates an MCP server, but it is NOT a public agent surface. It exists to serve the iCallAgent agent RUNTIME during live calls (knowledge-base search, CRM actions, integrations) over SSE a
  name: iCallAgent Public API (candidate MCP)
  slug: icallagent-public-api-candidate-mcp
modified: '2026-09-15'
name: iCallAgent Public API
nav: Providers
network: true
overview: 'iCallAgent Public API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Campaigns API, Contacts API, and 2 more. Tagged areas include Voice AI, voice ai assistant, Conversational AI, Voice Agents, and telephony / CPaaS.


  The iCallAgent Public API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  iCallAgent Public API''s developer surface includes authentication, pricing, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: iCallAgent Public API Plans Pricing
  plan_count: 2
  slug: icallagent-public-api-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: iCallAgent Public API Rate Limits
  slug: icallagent-public-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: iCallAgent Public API API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: icallagent-public-api-rules
scopes:
- name: iCallAgent Public API Scopes
  scope_count: 3
  slug: icallagent-public-api-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 20.4
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 47.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.26
  coverage:
    artifact_dirs: 34
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 62.8
    developer_ergonomics: 41.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 51.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/icallagent-public-api/icallagent-public-api-2026-10-11T105624.png
security:
- kind: authentication
  name: iCallAgent Public API Authentication
  slug: icallagent-public-api-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: iCallAgent Public API Domain Security
  slug: icallagent-public-api-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Launch an outbound calling campaign
  slug: icallagent-public-api-launch-outbound-campaign
  url: https://artifacts.apis.io/icallagent-public-api/skills/icallagent-public-api-launch-outbound-campaign.md
- name: Subscribe to call outcomes
  slug: icallagent-public-api-subscribe-call-outcomes
  url: https://artifacts.apis.io/icallagent-public-api/skills/icallagent-public-api-subscribe-call-outcomes.md
slug: icallagent-public-api
tags:
- Voice AI
- voice ai assistant
- Conversational AI
- Voice Agents
- telephony / CPaaS
- contact center / CCaaS
- Outbound Calling
- speech (ASR/TTS)
- agent tools / MCP
website: https://icallagent.com
---
