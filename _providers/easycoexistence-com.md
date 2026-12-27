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
  - security
  - sandbox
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: easyCoexistence Agentic Access
  operation_count: 36
  slug: easycoexistence-com-agentic-access
  summary_line: 36 operations · 18 acting
api_count: 1
apis:
- baseURL: https://easycoexistence.com/api/v1
  baseurl_source: declared
  description: The Automations API from easyCoexistence — 8 operation(s) for automations.
  name: easyCoexistence Automations API
  slug: easycoexistence-com-automations-api
- baseURL: https://easycoexistence.com/api/v1
  baseurl_source: declared
  description: The Connect sessions API from easyCoexistence — 2 operation(s) for connect sessions.
  name: easyCoexistence Connect sessions API
  slug: easycoexistence-com-connect-sessions-api
- baseURL: https://easycoexistence.com/api/v1
  baseurl_source: declared
  description: The Events API from easyCoexistence — 2 operation(s) for events.
  name: easyCoexistence Events API
  slug: easycoexistence-com-events-api
- baseURL: https://easycoexistence.com/api/v1
  baseurl_source: declared
  description: The Numbers API from easyCoexistence — 5 operation(s) for numbers.
  name: easyCoexistence Numbers API
  slug: easycoexistence-com-numbers-api
- baseURL: https://easycoexistence.com/api/v1
  baseurl_source: declared
  description: The Posts API from easyCoexistence — 5 operation(s) for posts.
  name: easyCoexistence Posts API
  slug: easycoexistence-com-posts-api
- baseURL: https://easycoexistence.com/api/v1
  baseurl_source: declared
  description: The Social channels API from easyCoexistence — 3 operation(s) for social channels.
  name: easyCoexistence Social channels API
  slug: easycoexistence-com-social-channels-api
artifact_total: 16
asyncapis:
- description: ''
  name: Easycoexistence Com Webhooks
  slug: easycoexistence-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/easycoexistence-com/capabilities/easycoexistence-com-capability-edges.yml
  title: easyCoexistence Business Capability Map
  type: CapabilityMap
  url: capabilities/easycoexistence-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/easycoexistence-com/agentic-access/easycoexistence-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easycoexistence-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/easycoexistence-com/plans/easycoexistence-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easycoexistence-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/rules/easycoexistence-com-rules.yml
  title: ''
  type: Spectral
  url: rules/easycoexistence-com-rules.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/json-ld/easycoexistence-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easycoexistence-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/vocabulary/easycoexistence-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easycoexistence-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/easycoexistence-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/asyncapi/easycoexistence-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/easycoexistence-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/data-model/easycoexistence-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easycoexistence-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/easycoexistence-com/changelog/easycoexistence-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/easycoexistence-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/conventions/easycoexistence-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/easycoexistence-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/conventions/easycoexistence-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/easycoexistence-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/easycoexistence-com/sandbox/easycoexistence-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/easycoexistence-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/easycoexistence-com/authentication/easycoexistence-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easycoexistence-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/errors/easycoexistence-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easycoexistence-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/easycoexistence-com/conformance/easycoexistence-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easycoexistence-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easycoexistence-com/llms/easycoexistence-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easycoexistence-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/easycoexistence-com/well-known/easycoexistence-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easycoexistence-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/easycoexistence-com/hosts/easycoexistence-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easycoexistence-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://easycoexistence.com/docs/whatsapp-coexistence-indonesia
- group: auth
  href: https://artifacts.apis.io/easycoexistence-com/security/easycoexistence-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easycoexistence-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easycoexistence.com
- group: docs
  title: ''
  type: Documentation
  url: https://easycoexistence.com/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easycoexistence.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easycoexistence.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://easycoexistence.com/easycoexistence-pricing
- group: start
  title: ''
  type: SignUp
  url: https://easycoexistence.com/signup
- group: start
  title: ''
  type: Login
  url: https://easycoexistence.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://easycoexistence.com/docs/api
created: '2026-11-22'
description: easyCoexistence provides a multichannel API and MCP server enabling AI agents like Claude and ChatGPT to publish, schedule, and manage social media posts across platforms such as WhatsApp, Instagram, TikTok, and Facebook. It offers tools for automating replies, handling comments, reading analytics, and receiving webhooks, all billed per connection with a pay‑as‑you‑go pricing model. The service includes a dashboard for monitoring connection health and supports integration via a REST API and webhooks, targeting developers building AI‑driven social media automation.
image: https://easycoexistence.com/opengraph-image.png?dc19a82c6df04bce
jsonld:
- class_count: 1
  name: Easycoexistence Com Context
  property_count: 1
  slug: easycoexistence-com-context
layout: provider
modified: '2026-11-22'
name: easyCoexistence
nav: Providers
network: true
overview: 'easyCoexistence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Automations API, Connect sessions API, Events API, and 3 more. Tagged areas include Company, Social Media, AI Integration, MCP Server, and Automation.


  The easyCoexistence catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  easyCoexistence''s developer surface includes changelog, sandbox, authentication, getting-started guide, documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: easyCoexistence Plans Pricing
  plan_count: 7
  slug: easycoexistence-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: easyCoexistence API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: easycoexistence-com-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.32
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 63.8
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: easyCoexistence Authentication
  slug: easycoexistence-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: easyCoexistence Domain Security
  slug: easycoexistence-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: easycoexistence-com-create-and-read-connect-session
  slug: easycoexistence-com-create-and-read-connect-session
  url: https://artifacts.apis.io/easycoexistence-com/skills/easycoexistence-com-create-and-read-connect-session.md
- name: easycoexistence-com-create-and-test-connection-automation
  slug: easycoexistence-com-create-and-test-connection-automation
  url: https://artifacts.apis.io/easycoexistence-com/skills/easycoexistence-com-create-and-test-connection-automation.md
- name: easycoexistence-com-create-post-with-media
  slug: easycoexistence-com-create-post-with-media
  url: https://artifacts.apis.io/easycoexistence-com/skills/easycoexistence-com-create-post-with-media.md
slug: easycoexistence-com
tags:
- Company
- Social Media
- AI Integration
- MCP Server
- Automation
website: https://easycoexistence.com
---
