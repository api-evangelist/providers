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
    agentic_access: derived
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Demio Agentic Access
  operation_count: 7
  slug: demio-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://my.demio.com/api/v1
  baseurl_source: declared
  description: Events, Event Sessions (Dates) and registration.
  name: Demio Events API
  phrasing_intents:
  - id: listEvents
    intent: List upcoming, past or automated events
    question: Which events are scheduled on my calendar right now?
  - id: getEvent
    intent: Get an event and its sessions
    question: What dates are scheduled for a particular event?
  - id: getEventSession
    intent: Get one event session
    question: What are the details of a specific event date?
  - id: registerForEvent
    intent: Register a person for an event
    question: How do I register a new attendee for a webinar?
  phrasing_ops: 4
  slug: demio-events-api
- baseURL: https://my.demio.com/api/v1
  baseurl_source: declared
  description: Authorization checks.
  name: Demio Intro API
  phrasing_intents:
  - id: pingViaHeaders
    intent: Check API credentials with headers
    question: Are my API key and secret valid when sent in the headers?
  - id: pingViaQuery
    intent: Check API credentials with a query ping
    question: How do I test my Demio API key and secret with a simple query string ping?
  phrasing_ops: 2
  slug: demio-intro-api
- baseURL: https://my.demio.com/api/v1
  baseurl_source: declared
  description: Participation and attendance reporting.
  name: Demio Reports API
  phrasing_intents:
  - id: listSessionParticipants
    intent: List participants of an event session
    question: Who attended a specific webinar session?
  phrasing_ops: 1
  slug: demio-reports-api
artifact_total: 15
asyncapis:
- description: ''
  name: Demio Events
  slug: demio-events
collections:
- collection_type: open
  name: Public Demio API
  slug: open-demio
common:
- group: agent
  href: https://artifacts.apis.io/demio/agentic-access/demio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/demio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/demio/security/demio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.demio.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://publicdemioapi.docs.apiary.io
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
  url: https://www.demio.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meetdemio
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
  url: https://www.demio.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.banzai.io/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.demio.com
- group: build
  title: ''
  type: Integrations
  url: https://www.demio.com/integrations
- group: docs
  href: https://artifacts.apis.io/demio/openapi/_original/demio-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/demio-openapi.yml
- group: other
  href: https://artifacts.apis.io/demio/openapi/demio-api-blueprint-original.apib
  title: ''
  type: APIBlueprint
  url: openapi/demio-api-blueprint-original.apib
- group: auth
  href: https://artifacts.apis.io/demio/authentication/demio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demio-authentication.yml
- group: design
  href: https://artifacts.apis.io/demio/conventions/demio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demio-conventions.yml
- group: design
  href: https://artifacts.apis.io/demio/errors/demio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/demio-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/demio/rate-limits/demio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/demio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/demio/plans/demio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/demio/lifecycle/demio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/demio/conformance/demio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demio-conformance.yml
- group: design
  href: https://artifacts.apis.io/demio/data-model/demio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/demio-data-model.yml
- group: start
  href: https://artifacts.apis.io/demio/sandbox/demio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/demio-sandbox.yml
- group: build
  href: https://artifacts.apis.io/demio/packages/demio-packages.yml
  title: ''
  type: Packages
  url: packages/demio-packages.yml
- group: build
  href: https://artifacts.apis.io/demio/packages/demio-packages.yml
  title: ''
  type: SDKs
  url: packages/demio-packages.yml
- group: design
  href: https://artifacts.apis.io/demio/components/demio-components.yml
  title: ''
  type: Components
  url: components/demio-components.yml
- group: build
  href: https://artifacts.apis.io/demio/mcp/demio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/demio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/demio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/demio/llms/demio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demio-llms.txt
- group: agent
  href: https://artifacts.apis.io/demio/llms/demio-help-center-llms.txt
  title: Demio Help Center llms.txt (provider-served, verbatim)
  type: LLMsTxt
  url: llms/demio-help-center-llms.txt
- group: other
  href: https://artifacts.apis.io/demio/overlays/demio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demio-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/demio/examples/demio-examples.yml
  title: ''
  type: Examples
  url: examples/demio-examples.yml
- group: commercial
  href: https://artifacts.apis.io/demio/terms/demio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/demio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/demio/privacy/demio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/demio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/demio/eligibility/demio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/demio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/demio/data-license/demio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/demio-data-license.yml
created: '2026-08-12'
description: 'Demio is a browser-based webinar and virtual-event platform built for B2B marketing and sales teams, operated by Banzai International, Inc. (NASDAQ: BNZI). It runs live, automated/evergreen, on-demand and series webinars with no attendee download, and pairs them with customizable registration pages, embeddable registration forms, in-session engagement tools (polls, handouts, featured actions, chat), recordings, Showcase event listings and post-webinar analytics. Its public developer surface is the Public Demio API — a key/secret authorized REST API at https://my.demio.com/api/v1 covering Events, Event Sessions (Dates), attendee registration with unique join links, and per-Session participation reporting. Demio documents the API as an Apiary API Blueprint, publishes burst rate limits and daily call quotas, runs a public Atlassian Statuspage, ships one first-party PHP SDK from its meetdemio GitHub organization, and offers a Zapier app with registration, join, no-show and event-update
  triggers for teams that do not want to call the API directly.'
finops:
- has_sources: true
  method: derived
  name: Demio Finops
  primary_unit: host / paid yearly
  service_category: ''
  slug: demio-finops
  template: false
image: https://cdn.prod.website-files.com/639df5c77a191c7268d2f9a2/63d939e13b301514d7b3dbab_60ee09e2a0845e4356fd7641_5a86d4765e69d200011f70a5_favicon-256.png
layout: provider
modified: '2026-09-16'
name: Demio
nav: Providers
network: true
overview: 'Demio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Events API, Intro API, and Reports API. Tagged areas include Company, Webinars, Virtual Events, Event Management, and Marketing.


  The Demio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Demio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Demio Plans Pricing
  plan_count: 6
  slug: demio-plans-pricing
- name: Demio Price Estimates
  plan_count: 0
  slug: demio-price-estimates
random_paper: 6
rate_limits:
- limit_count: 3
  name: Demio Rate Limits
  slug: demio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Demio API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: demio-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.33
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 24.6
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 51.3
  provenance:
    agentic_access: derived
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/demio/demio-2026-08-17T080854.png
security:
- kind: authentication
  name: Demio Authentication
  slug: demio-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Demio Domain Security
  slug: demio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Pull the attendance report for a webinar Session
  slug: demio-pull-session-attendance-report
  url: https://artifacts.apis.io/demio/skills/demio-pull-session-attendance-report.md
- name: Register an attendee and return their unique join link
  slug: demio-register-attendee-and-return-join-link
  url: https://artifacts.apis.io/demio/skills/demio-register-attendee-and-return-join-link.md
slug: demio
tags:
- Company
- Webinars
- Virtual Events
- Event Management
- Marketing
- Marketing Technology
- Demand Generation
- Video
- Engagement Marketing
- Lead Generation
- Software-as-a-Service
website: https://www.demio.com
---
