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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Nowsta Agentic Access
  operation_count: 6
  slug: nowsta-agentic-access
  summary_line: 6 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.nowsta.com
  baseurl_source: declared
  description: Bulk publication of clients referenced by events.
  name: Nowsta Clients API
  slug: nowsta-clients-api
- baseURL: https://api.nowsta.com
  baseurl_source: declared
  description: Bulk publication of events and their nested shifts.
  name: Nowsta Events API
  slug: nowsta-events-api
- baseURL: https://api.nowsta.com
  baseurl_source: declared
  description: Bulk publication of positions referenced by shifts.
  name: Nowsta Positions API
  slug: nowsta-positions-api
- baseURL: https://api.nowsta.com
  baseurl_source: declared
  description: Bulk publication of uniforms referenced by events.
  name: Nowsta Uniforms API
  slug: nowsta-uniforms-api
- baseURL: https://api.nowsta.com
  baseurl_source: declared
  description: Bulk publication of venues referenced by events.
  name: Nowsta Venues API
  slug: nowsta-venues-api
- baseURL: https://api.nowsta.com
  baseurl_source: declared
  description: Bulk publication of company users (workers).
  name: Nowsta Workers API
  slug: nowsta-workers-api
artifact_total: 13
collections:
- collection_type: open
  name: Nowsta Integration API
  slug: open-nowsta-integration
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nowsta.com/blog_category/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nowsta.com/blog_category/insights/feed/
- group: other
  href: https://artifacts.apis.io/nowsta/overlays/nowsta-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nowsta-integration-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nowsta/agentic-access/nowsta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nowsta-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.nowsta.com/
- group: docs
  title: Nowsta Integration API reference (archived)
  type: APIReference
  url: https://web.archive.org/web/20240603053309/https://developer.nowsta.com/
- group: operate
  title: ''
  type: Support
  url: https://community.nowsta.com/support/tickets/new
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/nowstasupport/en/
- group: company
  title: ''
  type: Blog
  url: https://www.nowsta.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nowsta.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nowsta
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nowsta.com/
- group: start
  title: Customer sign in
  type: Login
  url: https://app.nowsta.com/
- group: start
  title: ''
  type: Demo
  url: https://www.nowsta.com/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nowsta.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nowsta.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.nowsta.com/cookie-policy/
- group: design
  href: https://artifacts.apis.io/nowsta/lifecycle/nowsta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nowsta-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nowsta/conformance/nowsta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nowsta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nowsta/well-known/nowsta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nowsta-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nowsta/security/nowsta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowsta-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nowsta/mcp/nowsta-mcp.yml
  title: Candidate MCP tool surface derived from the Integration API (not published by Nowsta)
  type: X-MCPServerCandidate
  url: mcp/nowsta-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nowsta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nowsta/llms/nowsta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nowsta-llms.txt
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/nowsta-workers/id1172538924
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.nowsta.workers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nowsta
- group: other
  title: ''
  type: X
  url: https://x.com/nowsta
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/nowsta
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/nowsta/
- group: commercial
  href: https://artifacts.apis.io/nowsta/terms/nowsta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nowsta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nowsta/privacy/nowsta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nowsta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nowsta/eligibility/nowsta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nowsta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nowsta/ai-preferences/nowsta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nowsta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nowsta/data-license/nowsta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nowsta-data-license.yml
created: '2026-08-01'
description: Nowsta is a Brooklyn, New York workforce management platform for hourly, gig and contingent labor, used by more than 25,000 teams across hospitality and food service, events and venues, healthcare, logistics and distribution, education and retail. The platform covers the full shift lifecycle - talent sourcing and onboarding with a built-in ATS, AI-assisted shift scheduling with demand forecasting and templates, GPS/geofenced time and attendance with automated alerts and timesheet approval, labor-cost and compliance reporting, and payroll/accounting handoff - alongside a vendor management module for coordinating staffing agencies. Workers use a dedicated iOS/Android app and the my.nowsta.com portal to claim shifts, set availability and clock in; coordinators work in app.nowsta.com. For partners, Nowsta publishes an allow-listed Integration API that lets an upstream system (event management, CRM, catering or venue software) publish events, shifts, positions, venues, clients, uniforms
  and workers into Nowsta in bulk.
image: https://www.nowsta.com/wp-content/uploads/2025/02/cropped-nowsta-favicon-v2-270x270.png
layout: provider
modified: '2026-10-06'
name: Nowsta
nav: Providers
network: true
overview: 'Nowsta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Clients API, Events API, Positions API, and 3 more. Tagged areas include Workforce Management, Staff Scheduling, Shift Scheduling, Time and Attendance, and Hourly Workforce.


  The Nowsta catalog on APIs.io includes 1 Spectral governance ruleset.


  Nowsta''s developer surface includes engineering blog, API reference, support, and 32 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Nowsta API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: nowsta-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 18.8
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.76
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 59.3
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nowsta/nowsta-2026-08-07T185642.png
security:
- kind: authentication
  name: Nowsta Authentication
  slug: nowsta-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nowsta Domain Security
  slug: nowsta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Publish an event roster to Nowsta
  slug: nowsta-publish-event-roster
  url: https://artifacts.apis.io/nowsta/skills/nowsta-publish-event-roster.md
- name: Sync workers into Nowsta
  slug: nowsta-sync-workers
  url: https://artifacts.apis.io/nowsta/skills/nowsta-sync-workers.md
slug: nowsta
tags:
- Workforce Management
- Staff Scheduling
- Shift Scheduling
- Time and Attendance
- Hourly Workforce
- Gig Work
- Event Staffing
- Hospitality
- Staffing Agency
- Vendor Management
- Payroll
- Human Resources
website: https://www.nowsta.com/
---
