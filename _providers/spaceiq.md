---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SpaceIQ's (SiQ) GraphQL API. A single endpoint at https://api.spaceiq.com/queries accepts POST requests with a JSON query body and an access-token bearer header. Read operations cover companies, build
  name: SiQ GraphQL API
  slug: siq-graphql-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://eptura.com/discover-more/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://eptura.com/feed/
- group: auth
  href: https://artifacts.apis.io/spaceiq/security/spaceiq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spaceiq-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://eptura.com/spaceiq/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spaceiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spaceiq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.spaceiq.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.spaceiq.com/
- group: company
  title: ''
  type: Blog
  url: https://eptura.com/discover-more/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://eptura.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://eptura.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eptura.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eptura.com/terms/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eptura.com/
- group: auth
  title: ''
  type: Compliance
  url: https://security.eptura.com/
- group: auth
  title: ''
  type: Security
  url: https://security.eptura.com/
- group: auth
  href: https://artifacts.apis.io/spaceiq/authentication/spaceiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spaceiq-authentication.yml
- group: design
  href: https://artifacts.apis.io/spaceiq/conventions/spaceiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spaceiq-conventions.yml
- group: design
  href: https://artifacts.apis.io/spaceiq/errors/spaceiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spaceiq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spaceiq/data-model/spaceiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spaceiq-data-model.yml
- group: design
  href: https://artifacts.apis.io/spaceiq/lifecycle/spaceiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spaceiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spaceiq/conformance/spaceiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spaceiq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spaceiq/mcp/spaceiq-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spaceiq-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spaceiq/llms/spaceiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spaceiq-llms.txt
- group: agent
  href: https://artifacts.apis.io/spaceiq/well-known/spaceiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spaceiq-well-known.yml
- group: auth
  href: https://artifacts.apis.io/spaceiq/security/spaceiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spaceiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spaceiq/security/spaceiq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spaceiq-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/spaceiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'SpaceIQ (branded SiQ, now part of Eptura) is a workplace and space-management platform for optimizing physical office environments: space planning, desk and meeting-room booking, hoteling, moves management, wayfinding, floorplan management, occupancy analytics, building-attendance reporting, and real-estate forecasting. SpaceIQ exposes a GraphQL API (schema version 1.7) at api.spaceiq.com/queries for reading workplace data (companies, buildings, floors, spaces, departments, employees, meeting-room calendars, map images, and reports/exports) and for creating and deleting meeting-room calendar events. All access is over HTTPS with an admin/IT-generated access token; the schema is fully introspectable.'
image: https://eptura.com/spaceiq/
layout: provider
modified: '2026-10-06'
name: SpaceIQ
nav: Providers
network: true
overview: 'SpaceIQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workplace Management, Space Management, Facilities Management, and Desk Booking.


  SpaceIQ''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, support, authentication, and 21 more developer resources.'
random_paper: 22
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 30.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 33.2
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spaceiq/spaceiq-2026-09-02T160308.png
security:
- kind: authentication
  name: SpaceIQ Authentication
  slug: spaceiq-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SpaceIQ Domain Security
  slug: spaceiq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SpaceIQ Vulnerability Disclosure
  slug: spaceiq-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: SpaceIQ Trust Center
  slug: spaceiq-trust-center
  summary_line: ISO 27001, FedRAMP, GDPR
skill_count: 2
skills:
- name: Book a meeting room
  slug: spaceiq-book-meeting-room
  url: https://artifacts.apis.io/spaceiq/skills/spaceiq-book-meeting-room.md
- name: Explore the workplace hierarchy and find people
  slug: spaceiq-explore-workplace
  url: https://artifacts.apis.io/spaceiq/skills/spaceiq-explore-workplace.md
slug: spaceiq
tags:
- Company
- Workplace Management
- Space Management
- Facilities Management
- Desk Booking
- Hoteling
- Meeting Rooms
- Occupancy Analytics
- Real Estate
- Floor Plans
- GraphQL
- IWMS
- Eptura
website: https://eptura.com/spaceiq/
---
