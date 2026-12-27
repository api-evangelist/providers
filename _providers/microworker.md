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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 2
  name: Microworker Agentic Access
  operation_count: 62
  slug: microworker-agentic-access
  summary_line: 62 operations · 40 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP) that lets an AI assistant price, post and follow Microworker tasks and review proofs with the user's own API key and scopes; published in the MCP registry as app.mi
  name: Microworker MCP server
  slug: microworker-mcp
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: Who the key belongs to, and the task categories.
  name: Microworker Account API
  slug: microworker-account-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: 'A funded task while it runs: change its words, post notes to the people working on it, change its places and pay, launch it again, or stop it and let the people on it finish. Pause, resume and cancel '
  name: Microworker Live tasks API
  slug: microworker-live-tasks-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: 'Your balance, ledger and funding invoices — and adding funds: an invoice, then its checkout page or an address for one coin.'
  name: Microworker Money API
  slug: microworker-money-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: 'Several tasks that belong together, named by one `order_ref`: one read of all of them, and pause, resume, cancel or stop them all at once.'
  name: Microworker Orders API
  slug: microworker-orders-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: What to pay per worker, before you post.
  name: Microworker Pricing API
  slug: microworker-pricing-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: 'Follow proofs and decide them. Our automatic review pays clear work by itself; you can refuse a proof (your first refusal of a proof asks the worker for a fix — `final: true` refuses at once), release'
  name: Microworker Review API
  slug: microworker-review-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: Create, edit, fund, pause and cancel your tasks.
  name: Microworker Tasks API
  slug: microworker-tasks-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: 'What we POST to your endpoints: one request per event, signed with the endpoint''s `secret`, with the WebhookEvent body. Any 2xx answer acknowledges it; anything else is retried with backoff for about '
  name: Microworker Webhook events API
  slug: microworker-webhook-events-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: 'Your webhook endpoints: add, change, test and follow their deliveries. The events themselves are under Webhook events.'
  name: Microworker Webhooks API
  slug: microworker-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Microworker Webhooks
  slug: microworker-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/microworker/security/microworker-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/microworker-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://microworker.app/api-docs/deprecation/
- group: design
  href: https://artifacts.apis.io/microworker/lifecycle/microworker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microworker-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/microworker/mcp/microworker-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microworker-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/microworker/well-known/microworker-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microworker-security.txt
- group: agent
  href: https://artifacts.apis.io/microworker/well-known/microworker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microworker-well-known.yml
- group: auth
  href: https://artifacts.apis.io/microworker/security/microworker-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microworker-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/microworker/vendors/microworker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microworker-vendors.yml
- group: agent
  href: https://artifacts.apis.io/microworker/agentic-access/microworker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microworker-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/microworker/rate-limits/microworker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microworker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microworker/plans/microworker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microworker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microworker/changelog/microworker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microworker-changelog.yml
- group: design
  href: https://artifacts.apis.io/microworker/conventions/microworker-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/microworker-conventions.yml
- group: design
  href: https://artifacts.apis.io/microworker/conventions/microworker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microworker-conventions.yml
- group: design
  href: https://artifacts.apis.io/microworker/errors/microworker-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/microworker-error-codes.yml
- group: build
  href: https://artifacts.apis.io/microworker/packages/microworker-packages.yml
  title: ''
  type: Packages
  url: packages/microworker-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://microworker.app/api-docs/sdk/
- group: auth
  href: https://artifacts.apis.io/microworker/authentication/microworker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microworker-authentication.yml
- group: agent
  href: https://artifacts.apis.io/microworker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/microworker/llms/microworker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microworker-llms.txt
- group: design
  href: https://artifacts.apis.io/microworker/rules/microworker-rules.yml
  title: ''
  type: Spectral
  url: rules/microworker-rules.yml
- group: design
  href: https://artifacts.apis.io/microworker/json-ld/microworker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microworker-context.jsonld
- group: design
  href: https://artifacts.apis.io/microworker/vocabulary/microworker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microworker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microworker/asyncapi/microworker-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/microworker-webhooks.yml
- group: design
  href: https://artifacts.apis.io/microworker/data-model/microworker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microworker-data-model.yml
- group: design
  href: https://artifacts.apis.io/microworker/errors/microworker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microworker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microworker/conformance/microworker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microworker-conformance.yml
- group: other
  href: https://artifacts.apis.io/microworker/hosts/microworker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microworker-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://microworker.app/developers/
- group: auth
  href: https://artifacts.apis.io/microworker/security/microworker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microworker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microworker.app
- group: docs
  title: ''
  type: Documentation
  url: https://microworker.app/developers
- group: operate
  title: ''
  type: Support
  url: https://microworker.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://microworker.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://microworker.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://microworker.app/register
- group: commercial
  href: https://artifacts.apis.io/microworker/terms/microworker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microworker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microworker/privacy/microworker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microworker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microworker/eligibility/microworker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microworker-eligibility.yml
- group: docs
  title: ''
  type: APIReference
  url: https://microworker.app/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://microworker.app/api-docs/#description/quickstart
- group: build
  title: ''
  type: Postman
  url: https://microworker.app/api-docs/sdk/microworker.postman_collection.json
- group: commercial
  title: ''
  type: Pricing
  url: https://microworker.app/api-docs/guide/#amounts-and-fees
- group: other
  title: ''
  type: APIsJSON
  url: https://microworker.app/apis.json
- group: other
  title: ''
  type: APICatalog
  url: https://microworker.app/.well-known/api-catalog
- group: start
  title: ''
  type: Console
  url: https://microworker.app/api-docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://microworker.app/developers/#changelog
created: '2026-10-22'
description: 'Microworker.app is a marketplace for small paid online tasks: employers post and fund tasks such as sign-ups, app tests, data checks, surveys and short video clips, workers complete them and send proof, and automated checks decide most proofs within seconds. Its public REST API (OpenAPI 3.1, API-key auth with Bearer or X-API-Key) lets employers create, fund and manage tasks and orders, review submissions and disputes, add deposits, and receive signed webhooks for each submission and task event, with official JavaScript and Python client libraries.'
image: https://microworker.app/assets/og-image-v3.png
json_schemas:
- name: LiveEditBody
  property_count: 6
  slug: microworker-live-edit-body
- name: ResizeResult
  property_count: 11
  slug: microworker-resize-result
- name: Submission
  property_count: 29
  slug: microworker-submission
- name: TaskCreate
  property_count: 19
  slug: microworker-task-create
- name: Task
  property_count: 35
  slug: microworker-task
- name: TaskUpdate
  property_count: 14
  slug: microworker-task-update
jsonld:
- class_count: 30
  name: Microworker Context
  property_count: 156
  slug: microworker-context
layout: provider
mcp_servers:
- description: Remote MCP server at microworker.app over streamable HTTP requiring an API key; 12 tools listed.
  name: Microworker MCP server
  slug: microworker-mcp-server
modified: '2026-12-11'
name: Microworker
nav: Providers
network: true
overview: 'Microworker publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Live tasks API, Money API, and 7 more. Tagged areas include Crowdsourcing, Data Entry, Gig Economy, Marketplace, and Microtasks.


  The Microworker catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Microworker''s developer surface includes changelog, authentication, documentation, support, signup flow, API reference, getting-started guide, and 40 more developer resources.'
plans:
- name: Microworker Plans Pricing
  plan_count: 3
  slug: microworker-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Microworker Rate Limits
  slug: microworker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Microworker API Rules
  rule_count: 69
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 10
  slug: microworker-rules
score:
  band: exemplar
  composite: 75.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 71.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.72
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 79.1
    developer_ergonomics: 73.8
    discoverability: 91.7
    operational_transparency: 66.7
  previous_composite: 75.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/microworker/microworker-2026-11-03T135554.png
security:
- kind: authentication
  name: Microworker Authentication
  slug: microworker-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Microworker Domain Security
  slug: microworker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microworker Vulnerability Disclosure
  slug: microworker-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: microworker-create-and-publish-task
  slug: microworker-create-and-publish-task
  url: https://artifacts.apis.io/microworker/skills/microworker-create-and-publish-task.md
- name: microworker-manage-live-task
  slug: microworker-manage-live-task
  url: https://artifacts.apis.io/microworker/skills/microworker-manage-live-task.md
- name: microworker-review-submissions
  slug: microworker-review-submissions
  url: https://artifacts.apis.io/microworker/skills/microworker-review-submissions.md
- name: microworker-webhook-setup-and-verify
  slug: microworker-webhook-setup-and-verify
  url: https://artifacts.apis.io/microworker/skills/microworker-webhook-setup-and-verify.md
slug: microworker
tags:
- Crowdsourcing
- Data Entry
- Gig Economy
- Marketplace
- Microtasks
- Social Media Engagement
- Surveys
- Testing
- Webhook
website: https://microworker.app
---
