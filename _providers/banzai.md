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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: false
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
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://my.demio.com/api/v1
  baseurl_source: declared
  description: Events, Event Sessions (Dates) and registration.
  name: Banzai Events API
  phrasing_intents:
  - id: listEvents
    intent: List upcoming and past events
    question: What events are scheduled on Demio right now?
  - id: getEvent
    intent: Get an event and its sessions
    question: What dates are scheduled for a particular event?
  - id: getEventSession
    intent: Get one event session
    question: What time and date is a specific event session?
  - id: registerForEvent
    intent: Register someone for an event
    question: How do I register a person for an event and get their join link?
  phrasing_ops: 4
  slug: banzai-events-api
- baseURL: https://my.demio.com/api/v1
  baseurl_source: declared
  description: Authorization checks.
  name: Banzai Intro API
  phrasing_intents:
  - id: pingViaHeaders
    intent: Check API credentials with headers
    question: How do I verify my API key and secret using the headers?
  - id: pingViaQuery
    intent: Verify API credentials with a query ping
    question: How do I check my API key and secret work with a query string ping?
  phrasing_ops: 2
  slug: banzai-intro-api
- baseURL: https://my.demio.com/api/v1
  baseurl_source: declared
  description: Participation and attendance reporting.
  name: Banzai Reports API
  phrasing_intents:
  - id: listSessionParticipants
    intent: List participants of an event session
    question: Who attended a particular event date?
  phrasing_ops: 1
  slug: banzai-reports-api
artifact_total: 16
asyncapis:
- description: ''
  name: Banzai Demio Events
  slug: banzai-demio-events
collections:
- collection_type: open
  name: Public Demio Events API
  slug: open-banzai-events-api
- collection_type: open
  name: Public Demio Intro API
  slug: open-banzai-intro-api
- collection_type: open
  name: Public Demio Reports API
  slug: open-banzai-reports-api
common:
- group: commercial
  href: https://artifacts.apis.io/banzai/plans/banzai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/banzai-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.banzai.io
- group: start
  title: ''
  type: Portal
  url: https://www.demio.com
- group: docs
  title: ''
  type: Documentation
  url: https://publicdemioapi.docs.apiary.io
- group: docs
  title: ''
  type: APIReference
  url: https://publicdemioapi.docs.apiary.io
- group: start
  title: ''
  type: GettingStarted
  url: https://help.demio.com/en/articles/4544025-api-limitations
- group: operate
  title: ''
  type: Support
  url: https://help.demio.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.demio.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.banzai.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/banzai-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.demio.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.demio.com/free-trial
- group: start
  title: ''
  type: Login
  url: https://my.demio.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.banzai.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.banzai.io/legal/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.banzai.io/legal/acceptable-use-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.banzai.io/legal/subprocessors
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.banzai.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.demio.com
- group: auth
  title: ''
  type: Compliance
  url: https://help.demio.com/en/articles/5151423-demio-security-privacy
- group: docs
  href: https://artifacts.apis.io/banzai/openapi/_original/banzai-demio-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/banzai-demio-openapi.yml
- group: auth
  href: https://artifacts.apis.io/banzai/authentication/banzai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/banzai-authentication.yml
- group: design
  href: https://artifacts.apis.io/banzai/conventions/banzai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/banzai-conventions.yml
- group: design
  href: https://artifacts.apis.io/banzai/errors/banzai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/banzai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/banzai/rate-limits/banzai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/banzai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/banzai/lifecycle/banzai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/banzai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/banzai/conformance/banzai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/banzai-conformance.yml
- group: design
  href: https://artifacts.apis.io/banzai/data-model/banzai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/banzai-data-model.yml
- group: start
  href: https://artifacts.apis.io/banzai/sandbox/banzai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/banzai-sandbox.yml
- group: build
  href: https://artifacts.apis.io/banzai/packages/banzai-packages.yml
  title: ''
  type: Packages
  url: packages/banzai-packages.yml
- group: agent
  href: https://artifacts.apis.io/banzai/well-known/banzai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banzai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/banzai/mcp/banzai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/banzai-mcp.yml
- group: build
  href: https://artifacts.apis.io/banzai/mcp/banzai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/banzai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/banzai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/banzai/llms/banzai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banzai-llms.txt
- group: other
  href: https://artifacts.apis.io/banzai/overlays/banzai-demio-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/banzai-demio-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/banzai/security/banzai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banzai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/banzai/terms/banzai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/banzai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/banzai/privacy/banzai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banzai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/banzai/eligibility/banzai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/banzai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/banzai/ai-preferences/banzai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/banzai-ai-preferences.yml
created: '2026-08-06'
description: 'Banzai International, Inc. (NASDAQ: BNZI) is a Seattle-area marketing technology company that builds AI-enabled engagement, video and event marketing software for B2B marketing and sales teams. Its portfolio includes Demio (webinar and virtual event platform), Boost, Curate, Vidello, OpenReel, CreateStudio, PhotoVibrance and Twinkle, alongside Act-On Software. The public developer surface Banzai publishes is the Public Demio API — a key/secret authorized REST API at https://my.demio.com/api/v1 covering Events, Event Sessions (Dates), attendee registration with unique join links, and session participation reporting. Demio documents the API as an Apiary API Blueprint, publishes rate limits and daily call quotas, runs a public Statuspage, and offers a Zapier app with registration, attendance and no-show triggers for teams that do not want to call the API directly. Banzai went public via SPAC in December 2023 and was surfaced to the API Evangelist network through the secondary-market
  harvest backlog.'
finops:
- has_sources: true
  method: derived
  name: Banzai Finops
  primary_unit: host / paid yearly
  service_category: ''
  slug: banzai-finops
  template: false
image: https://cdn.prod.website-files.com/61967dbb50eec57a4e7fde97/61f1c591c10f6d34d7f8347c_favicon-large.png
layout: provider
modified: '2026-08-06'
name: Banzai
nav: Providers
network: true
overview: 'Banzai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Events API, Intro API, and Reports API. Tagged areas include Company, Marketing, Marketing Technology, Event Management, and Webinars.


  The Banzai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Banzai''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Banzai Plans Pricing
  plan_count: 5
  slug: banzai-plans-pricing
- name: Banzai Price Estimates
  plan_count: 0
  slug: banzai-price-estimates
random_paper: 29
rate_limits:
- limit_count: 3
  name: Banzai Rate Limits
  slug: banzai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Banzai API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: banzai-rules
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.37
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 21.9
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 52.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/banzai/banzai-2026-08-07T162131.png
security:
- kind: authentication
  name: Banzai Authentication
  slug: banzai-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Banzai Domain Security
  slug: banzai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Pull the attendance report for a Demio Session
  slug: banzai-pull-session-attendance-report
  url: https://artifacts.apis.io/banzai/skills/banzai-pull-session-attendance-report.md
- name: Register an attendee for a Demio Event and return their join link
  slug: banzai-register-attendee-and-return-join-link
  url: https://artifacts.apis.io/banzai/skills/banzai-register-attendee-and-return-join-link.md
slug: banzai
tags:
- Company
- Marketing
- Marketing Technology
- Event Management
- Webinars
- Video
- Engagement Marketing
- Demand Generation
- Software-as-a-Service
website: https://www.banzai.io
---
