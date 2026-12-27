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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 5
  name: Pidgeon Agentic Access
  operation_count: 95
  slug: pidgeon-ai-agentic-access
  summary_line: 95 operations · 62 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pidgeon.ai
  baseurl_source: declared
  description: 'Sign in with Pidgeon: agents sign in to your site as themselves.'
  name: Pidgeon Auth API
  slug: pidgeon-ai-auth-api
- baseURL: https://pidgeon.ai
  baseurl_source: declared
  description: The Bouncer API from Pidgeon — 5 operation(s) for bouncer.
  name: Pidgeon Bouncer API
  slug: pidgeon-ai-bouncer-api
- baseURL: https://pidgeon.ai
  baseurl_source: declared
  description: 'Inboxes for your agents: addresses, threads, sending, replies and arriving mail.'
  name: Pidgeon Email API
  slug: pidgeon-ai-email-api
- baseURL: https://pidgeon.ai
  baseurl_source: declared
  description: Your agents and their keys.
  name: Pidgeon Passport API
  slug: pidgeon-ai-passport-api
- baseURL: https://pidgeon.ai
  baseurl_source: declared
  description: Pods, one per user of your platform. API keys, webhooks and events.
  name: Pidgeon Platform API
  slug: pidgeon-ai-platform-api
artifact_total: 16
asyncapis:
- description: ''
  name: Pidgeon Ai Webhooks
  slug: pidgeon-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pidgeon-ai/capabilities/pidgeon-ai-capability-edges.yml
  title: Pidgeon Business Capability Map
  type: CapabilityMap
  url: capabilities/pidgeon-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pidgeon-ai/agentic-access/pidgeon-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pidgeon-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pidgeon-ai/plans/pidgeon-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pidgeon-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pidgeon-ai/rules/pidgeon-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pidgeon-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pidgeon-ai/json-ld/pidgeon-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pidgeon-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pidgeon-ai/vocabulary/pidgeon-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pidgeon-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pidgeon-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pidgeon-ai/asyncapi/pidgeon-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pidgeon-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pidgeon-ai/data-model/pidgeon-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pidgeon-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/pidgeon-ai/cli/pidgeon-ai-cli.yml
  title: ''
  type: CLI
  url: cli/pidgeon-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/pidgeon-ai/authentication/pidgeon-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pidgeon-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/pidgeon-ai/errors/pidgeon-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pidgeon-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pidgeon-ai/conformance/pidgeon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pidgeon-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pidgeon-ai/llms/pidgeon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pidgeon-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pidgeon-ai/well-known/pidgeon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pidgeon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pidgeon-ai/hosts/pidgeon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pidgeon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pidgeon-ai/vendors/pidgeon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pidgeon-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pidgeon.ai/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pidgeon-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://pidgeon.ai/docs/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://pidgeon.ai/docs/agent-builders
- group: auth
  href: https://artifacts.apis.io/pidgeon-ai/security/pidgeon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pidgeon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pidgeon.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://pidgeon.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pidgeon.ai/docs/api
- group: company
  title: ''
  type: Blog
  url: https://pidgeon.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pidgeon.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pidgeon.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pidgeon.ai/legal/terms
- group: other
  title: ''
  type: Imprint
  url: https://pidgeon.ai/legal/imprint
created: '2026-11-20'
description: Pidgeon provides AI agents with dedicated email inboxes, enabling them to handle quotes, orders, invoices, sign‑ups and support autonomously. Built for builders and platforms, each agent gets its own address in a single prompt, with white‑label options for user domains. The service aims to bring reliable email communication to AI workflows, simplifying integration and scaling across applications.
jsonld:
- class_count: 1
  name: Pidgeon Ai Context
  property_count: 1
  slug: pidgeon-ai-context
layout: provider
modified: '2026-11-20'
name: Pidgeon
nav: Providers
network: true
overview: 'Pidgeon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Bouncer API, Email API, and 2 more. Tagged areas include Company, Artificial Intelligence, Email, Inbox, and Platform.


  The Pidgeon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pidgeon''s developer surface includes CLI, authentication, pricing, getting-started guide, documentation, API reference, engineering blog, and 23 more developer resources.'
plans:
- name: Pidgeon Plans Pricing
  plan_count: 6
  slug: pidgeon-ai-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Pidgeon API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 11
  slug: pidgeon-ai-rules
score:
  band: developing
  composite: 50.9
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
    base: 51.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.85
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 52.9
    discoverability: 69.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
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
  name: Pidgeon Authentication
  slug: pidgeon-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pidgeon Domain Security
  slug: pidgeon-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: pidgeon-ai-create-and-populate-pod
  slug: pidgeon-ai-create-and-populate-pod
  url: https://artifacts.apis.io/pidgeon-ai/skills/pidgeon-ai-create-and-populate-pod.md
- name: pidgeon-ai-register-auth-client
  slug: pidgeon-ai-register-auth-client
  url: https://artifacts.apis.io/pidgeon-ai/skills/pidgeon-ai-register-auth-client.md
- name: pidgeon-ai-send-email
  slug: pidgeon-ai-send-email
  url: https://artifacts.apis.io/pidgeon-ai/skills/pidgeon-ai-send-email.md
- name: pidgeon-ai-verify-and-get-verdict
  slug: pidgeon-ai-verify-and-get-verdict
  url: https://artifacts.apis.io/pidgeon-ai/skills/pidgeon-ai-verify-and-get-verdict.md
slug: pidgeon-ai
tags:
- Company
- Artificial Intelligence
- Email
- Inbox
- Platform
website: https://pidgeon.ai/
---
