---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 72.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: 'Identity, balance and usage. GET /v1/account doubles as a key check: what this key is, may do and is limited to.'
  name: Tembrica Account API
  slug: tembrica-com-account-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: 'What only the account owner may decide, asked by this credential: the owner answers on the page at `url`; you read the answer here.'
  name: Tembrica Approvals API
  slug: tembrica-com-approvals-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: 'Money in: the site''s token packs, bought on a page a person pays on (hosted or embedded). Any key may open one — it spends nothing.'
  name: Tembrica Billing API
  slug: tembrica-com-billing-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: Catalogue and contracts. No key required.
  name: Tembrica Discovery API
  slug: tembrica-com-discovery-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: The Feedback API from Tembrica, for feedback.
  name: Tembrica Feedback API
  slug: tembrica-com-feedback-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: Staging inputs for server-lane tools, collecting their output files.
  name: Tembrica Files API
  slug: tembrica-com-files-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: The Guide API from Tembrica, for guide.
  name: Tembrica Guide API
  slug: tembrica-com-guide-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: Managing the account's keys from code — Admin keys only. Admin keys themselves are made by a person in Settings → API.
  name: Tembrica Keys API
  slug: tembrica-com-keys-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: Executing tools and inspecting past executions.
  name: Tembrica Runs API
  slug: tembrica-com-runs-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: 'An agent without a key begins by itself: a key at once, one page for its person. No key required.'
  name: Tembrica Start API
  slug: tembrica-com-start-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: One operation per tool, generated from the manifest.
  name: Tembrica Tools API
  slug: tembrica-com-tools-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: 'What was sent to your webhook address: every event, every attempt and its answer; sending one again. Webhook endpoints: addresses an agent makes for the account''s events, each with its own signing sec'
  name: Tembrica Webhooks API
  slug: tembrica-com-webhooks-api
- baseURL: https://tembrica.com
  baseurl_source: declared
  description: 'The person''s account run by an agent: profile, résumé, expert page, experience, preferences, bookmarks, facts and consents, Premium, payments, My generations, support, export, deletion, e-mail. What o'
  name: Tembrica Your account API
  slug: tembrica-com-your-account-api
artifact_total: 33
asyncapis:
- description: ''
  name: Tembrica Com Webhooks
  slug: tembrica-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/tembrica-com/rules/tembrica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tembrica-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/json-ld/tembrica-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tembrica-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tembrica-com/vocabulary/tembrica-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tembrica-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tembrica-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/asyncapi/tembrica-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tembrica-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/data-model/tembrica-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tembrica-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/conventions/tembrica-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tembrica-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/conventions/tembrica-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tembrica-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tembrica-com/security/tembrica-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tembrica-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tembrica-com/authentication/tembrica-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tembrica-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/tembrica-com/lifecycle/tembrica-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tembrica-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/lifecycle/tembrica-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tembrica-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/errors/tembrica-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tembrica-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tembrica-com/conformance/tembrica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tembrica-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tembrica-com/llms/tembrica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tembrica-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tembrica-com/a2a/tembrica-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tembrica-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tembrica-com/mcp/tembrica-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tembrica-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tembrica-com/well-known/tembrica-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tembrica-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tembrica-com/well-known/tembrica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tembrica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tembrica-com/hosts/tembrica-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tembrica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tembrica-com/vendors/tembrica-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tembrica-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://tembrica.com/en/register?tab=pro
- group: commercial
  title: ''
  type: Pricing
  url: https://tembrica.com/en/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://tembrica.com/en/whats-new
- group: auth
  href: https://artifacts.apis.io/tembrica-com/scopes/tembrica-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tembrica-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tembrica-com/security/tembrica-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tembrica-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tembrica-com/security/tembrica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tembrica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tembrica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tembrica.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://tembrica.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tembrica.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tembrica.com/en/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://tembrica.com/docs/api/overview
- group: docs
  title: ''
  type: APIReference
  url: https://tembrica.com/docs/api
created: '2026-12-25'
description: Tembrica provides a suite of online tools for audio, video, image processing, health, games and everyday tasks. Users can edit, convert, enhance media files, generate music or speech, and run various diagnostics directly in the browser without installing software. The platform offers both free tools and premium features with AI assistance, targeting creators, developers, and casual users seeking quick, web‑based solutions.
image: https://tembrica.com/images/og/en/home.png?v=1788674969
json_schemas:
- name: Account
  property_count: 10
  slug: tembrica-com-account
- name: Batch
  property_count: 16
  slug: tembrica-com-batch
- name: GuideAnswer
  property_count: 15
  slug: tembrica-com-guide-answer
- name: RobotWork
  property_count: 8
  slug: tembrica-com-robot-work
- name: Run
  property_count: 26
  slug: tembrica-com-run
- name: VideoWidget
  property_count: 20
  slug: tembrica-com-video-widget
jsonld:
- class_count: 63
  name: Tembrica Com Context
  property_count: 356
  slug: tembrica-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at tembrica.com.
  name: Tembrica MCP Server
  slug: tembrica-com-mcp-yml
modified: '2026-12-25'
name: Tembrica
nav: Providers
network: true
overview: 'Tembrica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Approvals API, Billing API, and 10 more. Tagged areas include Company, Tools, Audio, Video, and Artificial Intelligence.


  The Tembrica catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tembrica''s developer surface includes authentication, signup flow, pricing, changelog, documentation, engineering blog, getting-started guide, and 27 more developer resources.'
plans:
- name: Tembrica Plans Pricing
  plan_count: 0
  slug: tembrica-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Tembrica API Rules
  rule_count: 71
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 11
  slug: tembrica-com-rules
scopes:
- name: Tembrica Scopes
  scope_count: 26
  slug: tembrica-com-scopes
  summary_line: 26 scopes · authorizationCode/x-deviceAuthorization
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.81
      facet: regulatory
      mean: 15.1
      score: 40.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.63
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tembrica Authentication
  slug: tembrica-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tembrica Domain Security
  slug: tembrica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tembrica Vulnerability Disclosure
  slug: tembrica-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: tembrica-com-buy-token-pack
  slug: tembrica-com-buy-token-pack
  url: https://artifacts.apis.io/tembrica-com/skills/tembrica-com-buy-token-pack.md
- name: tembrica-com-files-download
  slug: tembrica-com-files-download
  url: https://artifacts.apis.io/tembrica-com/skills/tembrica-com-files-download.md
- name: tembrica-com-manage-batch-runs
  slug: tembrica-com-manage-batch-runs
  url: https://artifacts.apis.io/tembrica-com/skills/tembrica-com-manage-batch-runs.md
- name: tembrica-com-manage-webhook
  slug: tembrica-com-manage-webhook
  url: https://artifacts.apis.io/tembrica-com/skills/tembrica-com-manage-webhook.md
- name: tembrica-com-update-account-profile
  slug: tembrica-com-update-account-profile
  url: https://artifacts.apis.io/tembrica-com/skills/tembrica-com-update-account-profile.md
slug: tembrica-com
tags:
- Company
- Tools
- Audio
- Video
- Artificial Intelligence
website: https://tembrica.com/
---
