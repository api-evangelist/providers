---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: SERP Agent Agentic Access
  operation_count: 21
  slug: serp-agent-com-agentic-access
  summary_line: 21 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: Programmatic signup and account status.
  name: SERP Agent Accounts API
  slug: serp-agent-com-accounts-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: Create, list, and revoke API keys (max 5 active per account).
  name: SERP Agent API keys API
  slug: serp-agent-com-api-keys-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: 'Single-article SEO content generation (async: enqueue, then poll).'
  name: SERP Agent Articles API
  slug: serp-agent-com-articles-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: 'Technical SEO audit runs (async: enqueue, then poll).'
  name: SERP Agent Audits API
  slug: serp-agent-com-audits-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: Per-project subscriptions and prepaid credits (Creem checkout — a human completes payment in the browser).
  name: SERP Agent Billing API
  slug: serp-agent-com-billing-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: Report real leads from your own server, so articles can be judged by business outcome and not only by clicks.
  name: SERP Agent Conversions API
  slug: serp-agent-com-conversions-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: Public machine-readable pricing.
  name: SERP Agent Plans API
  slug: serp-agent-com-plans-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: 'Sites/domains the API works on. Sandbox keys: 1 project.'
  name: SERP Agent Projects API
  slug: serp-agent-com-projects-api
- baseURL: https://serp-agent.com
  baseurl_source: declared
  description: Outbound event notifications with HMAC signatures.
  name: SERP Agent Webhooks API
  slug: serp-agent-com-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Serp Agent Com Webhooks
  slug: serp-agent-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/serp-agent-com/capabilities/serp-agent-com-capability-edges.yml
  title: SERP Agent Business Capability Map
  type: CapabilityMap
  url: capabilities/serp-agent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/serp-agent-com/agentic-access/serp-agent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serp-agent-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/serp-agent-com/plans/serp-agent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serp-agent-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/rules/serp-agent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/serp-agent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/json-ld/serp-agent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serp-agent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/serp-agent-com/vocabulary/serp-agent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serp-agent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/serp-agent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/asyncapi/serp-agent-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/serp-agent-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/data-model/serp-agent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serp-agent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/conventions/serp-agent-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/serp-agent-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/conventions/serp-agent-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serp-agent-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serp-agent-com/security/serp-agent-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/serp-agent-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/serp-agent-com/authentication/serp-agent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serp-agent-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/errors/serp-agent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serp-agent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serp-agent-com/conformance/serp-agent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serp-agent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serp-agent-com/llms/serp-agent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serp-agent-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/serp-agent-com/well-known/serp-agent-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/serp-agent-com-security.txt
- group: auth
  href: https://artifacts.apis.io/serp-agent-com/well-known/serp-agent-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/serp-agent-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/serp-agent-com/well-known/serp-agent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serp-agent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/serp-agent-com/hosts/serp-agent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serp-agent-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serp-agent.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serp-agent.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://serp-agent.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.serp-agent.com/login
- group: company
  title: ''
  type: Blog
  url: https://serp-agent.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://serp-agent.com/docs/agents
- group: docs
  title: ''
  type: APIReference
  url: https://serp-agent.com/docs
- group: auth
  href: https://artifacts.apis.io/serp-agent-com/security/serp-agent-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/serp-agent-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/serp-agent-com/security/serp-agent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serp-agent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serp-agent.com/
created: '2026-11-24'
description: SERP Agent provides a complete SEO solution that audits websites, builds strategies, writes and publishes articles, and continuously tracks rankings across Google and AI search. The platform automates daily SEO tasks, offering features like keyword research, content generation, rank monitoring, and performance analytics, all on autopilot for businesses seeking to improve their online visibility.
image: https://serp-agent.com/storage/media/46a501c5-a013-4478-be91-a042deb72259.webp
json_schemas:
- name: Account
  property_count: 9
  slug: serp-agent-com-account
- name: Article
  property_count: 11
  slug: serp-agent-com-article
- name: CreditsOverview
  property_count: 7
  slug: serp-agent-com-credits-overview
- name: PlansDocument
  property_count: 8
  slug: serp-agent-com-plans-document
- name: ProjectDetail
  property_count: 11
  slug: serp-agent-com-project-detail
- name: Project
  property_count: 10
  slug: serp-agent-com-project
jsonld:
- class_count: 28
  name: Serp Agent Com Context
  property_count: 90
  slug: serp-agent-com-context
layout: provider
modified: '2026-11-24'
name: SERP Agent
nav: Providers
network: true
overview: 'SERP Agent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, API keys API, Articles API, and 6 more. Tagged areas include SEO, Automation, Marketing, Artificial Intelligence, and Software-as-a-Service.


  The SERP Agent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SERP Agent''s developer surface includes authentication, pricing, engineering blog, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: SERP Agent Plans Pricing
  plan_count: 2
  slug: serp-agent-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: SERP Agent API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 7
  slug: serp-agent-com-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.48
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SERP Agent Authentication
  slug: serp-agent-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SERP Agent Domain Security
  slug: serp-agent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SERP Agent Vulnerability Disclosure
  slug: serp-agent-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: serp-agent-com-audit-run-and-poll
  slug: serp-agent-com-audit-run-and-poll
  url: https://artifacts.apis.io/serp-agent-com/skills/serp-agent-com-audit-run-and-poll.md
- name: serp-agent-com-buy-subscription
  slug: serp-agent-com-buy-subscription
  url: https://artifacts.apis.io/serp-agent-com/skills/serp-agent-com-buy-subscription.md
- name: serp-agent-com-create-account
  slug: serp-agent-com-create-account
  url: https://artifacts.apis.io/serp-agent-com/skills/serp-agent-com-create-account.md
- name: serp-agent-com-create-project
  slug: serp-agent-com-create-project
  url: https://artifacts.apis.io/serp-agent-com/skills/serp-agent-com-create-project.md
- name: serp-agent-com-manage-webhooks
  slug: serp-agent-com-manage-webhooks
  url: https://artifacts.apis.io/serp-agent-com/skills/serp-agent-com-manage-webhooks.md
slug: serp-agent-com
tags:
- SEO
- Automation
- Marketing
- Artificial Intelligence
- Software-as-a-Service
website: https://serp-agent.com/
---
