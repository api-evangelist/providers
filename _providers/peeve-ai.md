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
  - rate-limits
  - security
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
    cli: quarter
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 2
  name: Peeve Agentic Access
  operation_count: 31
  slug: peeve-ai-agentic-access
  summary_line: 31 operations · 14 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Usage and satisfaction results.
  name: Peeve Analytics API
  slug: peeve-ai-analytics-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Ask the agent a question from your backend and get a grounded answer.
  name: Peeve Ask API
  slug: peeve-ai-ask-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Guardrails and the kill switch.
  name: Peeve Configuration API
  slug: peeve-ai-configuration-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: 'Everyone Peeve knows about: **users** your product identified, and anonymous **visitors**. Filter with `?kind=`.'
  name: Peeve Contacts API
  slug: peeve-ai-contacts-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Hand-offs to a human, and their status.
  name: Peeve Hand Offs API
  slug: peeve-ai-hand-offs-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Visitors the agent qualified. Read and re-status only — capture happens through Peeve's own channels.
  name: Peeve Leads API
  slug: peeve-ai-leads-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Meetings booked through the agent.
  name: Peeve Meetings API
  slug: peeve-ai-meetings-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Agent conversations and their transcripts.
  name: Peeve Sessions API
  slug: peeve-ai-sessions-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Push your identified users into Peeve from your backend.
  name: Peeve Users API
  slug: peeve-ai-users-api
- baseURL: https://api.peeve.ai
  baseurl_source: declared
  description: Register and manage the endpoints Peeve delivers events to. Equivalent to the Connectors UI — an endpoint created here is the same row, with the same guarantees.
  name: Peeve Webhooks API
  slug: peeve-ai-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Peeve Ai Webhooks
  slug: peeve-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/peeve-ai/capabilities/peeve-ai-capability-edges.yml
  title: Peeve Business Capability Map
  type: CapabilityMap
  url: capabilities/peeve-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/peeve-ai/overlays/peeve-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/peeve-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/peeve-ai/agentic-access/peeve-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peeve-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/peeve-ai/rate-limits/peeve-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peeve-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peeve-ai/plans/peeve-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peeve-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peeve-ai/rules/peeve-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/peeve-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/peeve-ai/json-ld/peeve-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peeve-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/peeve-ai/vocabulary/peeve-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peeve-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peeve-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peeve-ai/asyncapi/peeve-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/peeve-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/peeve-ai/data-model/peeve-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peeve-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/peeve-ai/cli/peeve-ai-cli.yml
  title: ''
  type: CLI
  url: cli/peeve-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/peeve-ai/conventions/peeve-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/peeve-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://peeve.ai/trust/
- group: auth
  href: https://artifacts.apis.io/peeve-ai/authentication/peeve-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peeve-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/peeve-ai/errors/peeve-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peeve-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peeve-ai/conformance/peeve-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peeve-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peeve-ai/llms/peeve-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peeve-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/peeve-ai/a2a/peeve-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/peeve-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/peeve-ai/well-known/peeve-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peeve-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/peeve-ai/hosts/peeve-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peeve-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/peeve-ai/vendors/peeve-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peeve-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://peeve.ai/product/security/
- group: company
  title: ''
  type: Newsroom
  url: https://peeve.ai/press/
- group: start
  title: ''
  type: Login
  url: https://app.peeve.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/peeveai
- group: operate
  title: ''
  type: ChangeLog
  url: https://peeve.ai/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.peeve.ai/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/peeve-ai/security/peeve-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/peeve-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/peeve-ai/security/peeve-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peeve-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peeve.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.peeve.ai/api/overview
- group: company
  title: ''
  type: Blog
  url: https://peeve.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://peeve.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peeve.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peeve.ai/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://peeve.ai/solutions/support
created: '2026-11-13'
description: Peeve provides an AI‑powered customer support agent platform for SaaS companies. It automates answering, showing, doing, and hand‑off tasks through a multi‑modal interface, offering analytics, intent detection, and connector integrations. The service emphasizes privacy, security, and a managed control plane (MCP) for enterprise workflows, with transparent pricing and extensive documentation.
image: https://peeve.ai/api/og/default/
json_schemas:
- name: ListEnvelope
  property_count: 5
  slug: peeve-ai-list-envelope
- name: SessionObject
  property_count: 3
  slug: peeve-ai-session-object
- name: UsageObject
  property_count: 3
  slug: peeve-ai-usage-object
- name: UserPush
  property_count: 9
  slug: peeve-ai-user-push
- name: VendorTokenObject
  property_count: 3
  slug: peeve-ai-vendor-token-object
- name: WebhookEndpointWithSecret
  property_count: 3
  slug: peeve-ai-webhook-endpoint-with-secret
jsonld:
- class_count: 11
  name: Peeve Ai Context
  property_count: 92
  slug: peeve-ai-context
layout: provider
modified: '2026-11-13'
name: Peeve
nav: Providers
network: true
overview: 'Peeve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analytics API, Ask API, Configuration API, and 7 more. Tagged areas include AI Customer Support, Software-as-a-Service, In‑app Help, Backend Integration, and Analytics.


  The Peeve catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Peeve''s developer surface includes CLI, authentication, changelog, getting-started guide, documentation, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Peeve Plans Pricing
  plan_count: 3
  slug: peeve-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 9
  name: Peeve Rate Limits
  slug: peeve-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Peeve API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: peeve-ai-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.48
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Peeve Authentication
  slug: peeve-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Peeve Domain Security
  slug: peeve-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Peeve Trust Center
  slug: peeve-ai-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: peeve-ai-configure-guardrails
  slug: peeve-ai-configure-guardrails
  url: https://artifacts.apis.io/peeve-ai/skills/peeve-ai-configure-guardrails.md
- name: peeve-ai-manage-webhook-endpoints
  slug: peeve-ai-manage-webhook-endpoints
  url: https://artifacts.apis.io/peeve-ai/skills/peeve-ai-manage-webhook-endpoints.md
- name: peeve-ai-reply-handoff
  slug: peeve-ai-reply-handoff
  url: https://artifacts.apis.io/peeve-ai/skills/peeve-ai-reply-handoff.md
slug: peeve-ai
tags:
- AI Customer Support
- Software-as-a-Service
- In‑app Help
- Backend Integration
- Analytics
website: https://peeve.ai
---
