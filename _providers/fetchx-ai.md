---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: FetchX Agentic Access
  operation_count: 37
  slug: fetchx-ai-agentic-access
  summary_line: 37 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: Many URLs in one job, paced per site, with results by webhook or by page.
  name: FetchX Batches API
  slug: fetchx-ai-batches-api
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: A browser you drive yourself with Playwright, held to the hosts you allow, billed once per session.
  name: FetchX Browser sessions API
  slug: fetchx-ai-browser-sessions-api
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: 'A captcha your own crawler meets, solved: send what the page shows, get back the token or text to send the site. Charged only when solved.'
  name: FetchX Captchas API
  slug: fetchx-ai-captchas-api
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: Tell FetchX how it handled a page, and read staff's reply.
  name: FetchX Feedback API
  slug: fetchx-ai-feedback-api
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: Get URLs and read the results.
  name: FetchX Fetch API
  slug: fetchx-ai-fetch-api
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: Site logins FetchX signs in with when a page asks.
  name: FetchX Logins API
  slug: fetchx-ai-logins-api
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: Service status, without an API key.
  name: FetchX Service API
  slug: fetchx-ai-service-api
- baseURL: https://app.fetchx.ai
  baseurl_source: declared
  description: Credits and usage.
  name: FetchX Usage API
  slug: fetchx-ai-usage-api
artifact_total: 25
asyncapis:
- description: ''
  name: Fetchx Ai Webhooks
  slug: fetchx-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fetchx-ai/agentic-access/fetchx-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fetchx-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fetchx-ai/plans/fetchx-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fetchx-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/rules/fetchx-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fetchx-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/json-ld/fetchx-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fetchx-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fetchx-ai/vocabulary/fetchx-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fetchx-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fetchx-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/asyncapi/fetchx-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fetchx-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/data-model/fetchx-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fetchx-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fetchx-ai/changelog/fetchx-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fetchx-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/conventions/fetchx-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fetchx-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/conventions/fetchx-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fetchx-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fetchx-ai/authentication/fetchx-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fetchx-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/fetchx-ai/lifecycle/fetchx-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fetchx-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/lifecycle/fetchx-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fetchx-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/errors/fetchx-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fetchx-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fetchx-ai/conformance/fetchx-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchx-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchx-ai/llms/fetchx-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchx-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fetchx-ai/well-known/fetchx-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetchx-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fetchx-ai/hosts/fetchx-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fetchx-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetchx-ai/vendors/fetchx-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fetchx-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://fetchx.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fetchx.ai/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://fetchx.ai/changelog
- group: auth
  href: https://artifacts.apis.io/fetchx-ai/security/fetchx-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchx-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetchx.ai
- group: docs
  title: ''
  type: Documentation
  url: https://fetchx.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fetchx.ai/docs/fetch
- group: start
  title: ''
  type: GettingStarted
  url: https://fetchx.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fetchx.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fetchx.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fetchx.ai/privacy
- group: operate
  title: ''
  type: Status
  url: https://fetchx.ai/status
created: '2026-12-19'
description: FetchX provides a web scraping and web unblocker API that handles HTTP fetching, browser rendering, and captcha solving in a single call. Developers, data teams, and AI agents can request any public URL and receive HTML, markdown, screenshots, or structured JSON, with automatic routing through proxies, residential IPs, or a headless browser when needed. The service includes SDKs for Python and JavaScript, offers a free trial credit, and charges only for successful data retrievals, ensuring cost‑effective access to web content.
image: https://fetchx.ai/brand/social.png
json_schemas:
- name: BrowserSession
  property_count: 29
  slug: fetchx-ai-browser-session
- name: FetchRequest
  property_count: 36
  slug: fetchx-ai-fetch-request
- name: FetchResult
  property_count: 21
  slug: fetchx-ai-fetch-result
- name: Me
  property_count: 10
  slug: fetchx-ai-me
- name: NetworkCall
  property_count: 16
  slug: fetchx-ai-network-call
- name: Prices
  property_count: 12
  slug: fetchx-ai-prices
jsonld:
- class_count: 66
  name: Fetchx Ai Context
  property_count: 325
  slug: fetchx-ai-context
layout: provider
modified: '2026-12-19'
name: FetchX
nav: Providers
network: true
overview: 'FetchX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Batches API, Browser sessions API, Captchas API, and 5 more. Tagged areas include Company, Web Scraping, Artificial Intelligence, and Data.


  The FetchX catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FetchX''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, status page, and 25 more developer resources.'
plans:
- name: FetchX Plans Pricing
  plan_count: 5
  slug: fetchx-ai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: FetchX API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 15
  slug: fetchx-ai-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FetchX Authentication
  slug: fetchx-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FetchX Domain Security
  slug: fetchx-ai-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: fetchx-ai-browser-session-fill
  slug: fetchx-ai-browser-session-fill
  url: https://artifacts.apis.io/fetchx-ai/skills/fetchx-ai-browser-session-fill.md
- name: fetchx-ai-create-and-monitor-batch
  slug: fetchx-ai-create-and-monitor-batch
  url: https://artifacts.apis.io/fetchx-ai/skills/fetchx-ai-create-and-monitor-batch.md
- name: fetchx-ai-create-login
  slug: fetchx-ai-create-login
  url: https://artifacts.apis.io/fetchx-ai/skills/fetchx-ai-create-login.md
- name: fetchx-ai-fetch-url
  slug: fetchx-ai-fetch-url
  url: https://artifacts.apis.io/fetchx-ai/skills/fetchx-ai-fetch-url.md
slug: fetchx-ai
tags:
- Company
- Web Scraping
- Artificial Intelligence
- Data
website: https://fetchx.ai
---
