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
  - '{''url'': ''https://hubilo.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.virtualpro.com/ — a different registrable domain (hubilo.com -> virtualpro.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: hubilo Agentic Access
  operation_count: 30
  slug: hubilo-agentic-access
  summary_line: 30 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.hubilo.com
  baseurl_source: declared
  description: The Event API from hubilo — 3 operation(s) for event.
  name: hubilo Event API
  slug: hubilo-event-api
- baseURL: https://api.hubilo.com
  baseurl_source: declared
  description: The Exhibitor API from hubilo — 7 operation(s) for exhibitor.
  name: hubilo Exhibitor API
  slug: hubilo-exhibitor-api
- baseURL: https://api.hubilo.com
  baseurl_source: declared
  description: The Organiser API from hubilo — 1 operation(s) for organiser.
  name: hubilo Organiser API
  slug: hubilo-organiser-api
- baseURL: https://api.hubilo.com
  baseurl_source: declared
  description: The Session API from hubilo — 6 operation(s) for session.
  name: hubilo Session API
  slug: hubilo-session-api
- baseURL: https://api.hubilo.com
  baseurl_source: declared
  description: The Speaker API from hubilo — 2 operation(s) for speaker.
  name: hubilo Speaker API
  slug: hubilo-speaker-api
- baseURL: https://api.hubilo.com
  baseurl_source: declared
  description: The Upload Media API from hubilo — 2 operation(s) for upload media.
  name: hubilo Upload Media API
  slug: hubilo-upload-media-api
- baseURL: https://api.hubilo.com
  baseurl_source: declared
  description: The User API from hubilo — 9 operation(s) for user.
  name: hubilo User API
  slug: hubilo-user-api
artifact_total: 25
asyncapis:
- description: ''
  name: Hubilo Webhooks
  slug: hubilo-webhooks
collections:
- collection_type: open
  name: Hubilo (Virtual PRO) Public Event API
  slug: open-hubilo-event-api
- collection_type: open
  name: Hubilo (Virtual PRO) Public Event Exhibitor API
  slug: open-hubilo-exhibitor-api
- collection_type: open
  name: Hubilo (Virtual PRO) Public Event Organiser API
  slug: open-hubilo-organiser-api
- collection_type: open
  name: Hubilo (Virtual PRO) Public Event Session API
  slug: open-hubilo-session-api
- collection_type: open
  name: Hubilo (Virtual PRO) Public Event Speaker API
  slug: open-hubilo-speaker-api
- collection_type: open
  name: Hubilo (Virtual PRO) Public Event Upload Media API
  slug: open-hubilo-upload-media-api
- collection_type: open
  name: Hubilo (Virtual PRO) Public Event User API
  slug: open-hubilo-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/hubilo/plans/hubilo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubilo-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://hubilo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hubilo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hubilo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hubilo.com/
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/7951787/S1a4YSxN
- group: commercial
  title: ''
  type: Pricing
  url: https://www.virtualpro.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://admin.virtualpro.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtualpro.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brandlive.com/legal
- group: operate
  title: ''
  type: Support
  url: https://support.brandlive.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.hubilo.com/integrations
- group: docs
  href: https://artifacts.apis.io/hubilo/openapi/_original/hubilo-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/hubilo-openapi.yml
- group: auth
  href: https://artifacts.apis.io/hubilo/authentication/hubilo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubilo-authentication.yml
- group: design
  href: https://artifacts.apis.io/hubilo/conventions/hubilo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hubilo-conventions.yml
- group: design
  href: https://artifacts.apis.io/hubilo/errors/hubilo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hubilo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hubilo/data-model/hubilo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hubilo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hubilo/rate-limits/hubilo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hubilo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hubilo/lifecycle/hubilo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubilo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hubilo/changelog/hubilo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hubilo-changelog.yml
- group: design
  href: https://artifacts.apis.io/hubilo/conformance/hubilo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubilo-conformance.yml
- group: design
  href: https://artifacts.apis.io/hubilo/asyncapi/hubilo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hubilo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hubilo/mcp/hubilo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hubilo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hubilo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hubilo/llms/hubilo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubilo-llms.txt
- group: other
  href: https://artifacts.apis.io/hubilo/overlays/hubilo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hubilo-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hubilo/agentic-access/hubilo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hubilo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hubilo/security/hubilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubilo-domain-security.yml
created: '2026-07-17'
description: 'Hubilo (now branded Virtual PRO) is an enterprise virtual, hybrid, and in-person event platform used by conference producers and corporate event teams to create, promote, run, and analyze multi-session, multi-day events. Its Public API v1.2 lets organisers manage events, agenda sessions and tracks, speakers, attendees (users) and member groups, exhibitor booths, the organiser profile, and media uploads, plus a webhooks surface for activity notifications. Authentication is an organiser-level Access Token (Authorization: Bearer) and the API enforces a combined limit of 20 requests per second per organiser. Hubilo is a portfolio company of Balderton Capital.'
finops:
- has_sources: true
  method: derived
  name: hubilo Finops
  primary_unit: audience cap upgrade
  service_category: ''
  slug: hubilo-finops
  template: false
image: https://framerusercontent.com/images/WwfBR1oRs750Jqr5sx6xqvIOc.png
layout: provider
modified: '2026-07-19'
name: hubilo
nav: Providers
network: true
overview: 'hubilo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Event API, Exhibitor API, Organiser API, and 4 more. Tagged areas include Company, Event, Virtual Events, Webinars, and Event Management.


  The hubilo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  hubilo''s developer surface includes documentation, API reference, pricing, signup flow, support, authentication, changelog, and 21 more developer resources.'
plans:
- name: hubilo Plans Pricing
  plan_count: 15
  slug: hubilo-plans-pricing
- name: hubilo Price Estimates
  plan_count: 0
  slug: hubilo-price-estimates
random_paper: 3
rate_limits:
- limit_count: 1
  name: hubilo Rate Limits
  slug: hubilo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: hubilo API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: hubilo-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.85
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 21.5
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hubilo/hubilo-2026-07-25T221615.png
security:
- kind: authentication
  name: hubilo Authentication
  slug: hubilo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: hubilo Domain Security
  slug: hubilo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Build an event agenda in Hubilo
  slug: hubilo-build-agenda
  url: https://artifacts.apis.io/hubilo/skills/hubilo-build-agenda.md
- name: Sync event attendees into Hubilo
  slug: hubilo-sync-attendees
  url: https://artifacts.apis.io/hubilo/skills/hubilo-sync-attendees.md
slug: hubilo
tags:
- Company
- Event
- Virtual Events
- Webinars
- Event Management
- Hybrid Events
- Attendee Engagement
website: https://hubilo.com/
---
