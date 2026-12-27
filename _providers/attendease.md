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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Organization-level REST API (v2) spanning business units, events, members, attendees, session attendance, check-ins, partners, and contact lists. Authenticated with HMAC-SHA1 request signing (APIAuth)
  name: Attendease Organization API
  slug: attendease-organization-api
- description: Event-scoped REST API bound to a single event subdomain covering event properties, sessions and session instances, presenters, surveys, sponsors, rooms, venues, filters, and content. Authenticated wit
  name: Attendease Event API
  slug: attendease-event-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/attendease/security/attendease-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attendease-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventupplanner.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.attendease.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.attendease.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.attendease.com/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.attendease.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.attendease.com/
- group: operate
  title: ''
  type: Support
  url: https://eventupplanner.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://eventupplanner.com/blog/
- group: build
  title: ''
  type: Integrations
  url: https://eventupplanner.com/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eventupplanner.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventupplanner.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/attendease
- group: build
  href: https://artifacts.apis.io/attendease/packages/attendease-packages.yml
  title: ''
  type: Packages
  url: packages/attendease-packages.yml
- group: build
  href: https://artifacts.apis.io/attendease/packages/attendease-packages.yml
  title: ''
  type: SDKs
  url: packages/attendease-packages.yml
- group: auth
  href: https://artifacts.apis.io/attendease/authentication/attendease-authentication.yml
  title: ''
  type: Authentication
  url: authentication/attendease-authentication.yml
- group: design
  href: https://artifacts.apis.io/attendease/conventions/attendease-conventions.yml
  title: ''
  type: Conventions
  url: conventions/attendease-conventions.yml
- group: design
  href: https://artifacts.apis.io/attendease/errors/attendease-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/attendease-problem-types.yml
- group: design
  href: https://artifacts.apis.io/attendease/lifecycle/attendease-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/attendease-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/attendease/conformance/attendease-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attendease-conformance.yml
- group: design
  href: https://artifacts.apis.io/attendease/data-model/attendease-data-model.yml
  title: ''
  type: DataModel
  url: data-model/attendease-data-model.yml
- group: agent
  href: https://artifacts.apis.io/attendease/mcp/attendease-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/attendease-mcp.yml
- group: agent
  href: https://artifacts.apis.io/attendease/llms/attendease-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attendease-llms.txt
- group: design
  href: https://artifacts.apis.io/attendease/components/attendease-components.yml
  title: ''
  type: Components
  url: components/attendease-components.yml
- group: agent
  href: https://artifacts.apis.io/attendease/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/attendease/plans/attendease-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/attendease-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/attendease/rate-limits/attendease-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/attendease-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/attendease/conformance/attendease-conformance.yml
  title: ''
  type: Compliance
  url: conformance/attendease-conformance.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://eventupplanner.com/plans-and-pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.attendease.com/
- group: other
  title: ''
  type: Accessibility
  url: https://eventupplanner.com/accessibility/
- group: operate
  title: ''
  type: HelpCenter
  url: https://eventupplanner.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: ServicesAgreement
  url: https://eventupplanner.com/services-agreement/
- group: commercial
  href: https://artifacts.apis.io/attendease/terms/attendease-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/attendease-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/attendease/privacy/attendease-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/attendease-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/attendease/eligibility/attendease-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/attendease-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/attendease/ai-preferences/attendease-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/attendease-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/attendease/data-license/attendease-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/attendease-data-license.yml
created: '2026-07-17'
description: 'Attendease (now EventUp Planner, following its acquisition by Tripleseat) is an event and meeting management platform for planning, promoting, and running virtual, in-person, and hybrid events such as conferences, webinars, roadshows, and product launches. Attendease exposes a public developer API in two tiers: an Event API scoped to a single event subdomain (attendee tokens, sessions, presenters, surveys, sponsors, rooms, venues, and content) and an Organization API (`/api/v2/`) that spans business units, events, members, attendees, session attendance, check-ins, partners, and contact lists. The Organization API is authenticated with HMAC-SHA1 request signing (`Authorization: APIAuth access_key:signature`) while the Event API uses attendee/event tokens and HTTP Basic auth. First-party JavaScript and Ruby SDKs plus a Jekyll plugin are published to npm and RubyGems.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/attendease.png
layout: provider
modified: '2026-08-13'
name: Attendease
nav: Providers
network: true
overview: 'Attendease is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Event Management, Event Marketing, and Conferences.


  Attendease''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, pricing, and 31 more developer resources.'
plans:
- name: Attendease Plans Pricing
  plan_count: 3
  slug: attendease-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Attendease Rate Limits
  slug: attendease-rate-limits
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 36.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 77.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 37.1
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/attendease/attendease-2026-07-25T201628.png
security:
- kind: authentication
  name: Attendease Authentication
  slug: attendease-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Attendease Domain Security
  slug: attendease-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: attendease-contact-lists
  slug: attendease-contact-lists
  url: https://artifacts.apis.io/attendease/skills/attendease-contact-lists.md
- name: attendease-event-checkin
  slug: attendease-event-checkin
  url: https://artifacts.apis.io/attendease/skills/attendease-event-checkin.md
slug: attendease
tags:
- Company
- Event
- Event Management
- Event Marketing
- Conferences
- Webinars
- Attendees
- Registration
- Software-as-a-Service
website: https://eventupplanner.com
---
