---
access_model:
  confidence: high
  label: Docs public, access sales-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developers.cvent.com/docs/legacy-api/jifflenow-api/introduction
  - https://developers.cvent.com/docs/legacy-api/jifflenow-api/getting-started
  - '{''url'': ''https://www.jifflenow.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.cvent.com/en/event-marketing-management/cvent-jifflenow — a different registrable domain (jifflenow.com -> cvent.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Jifflenow REST API exposes the meeting-automation core of Cvent Jifflenow as JSON over HTTPS. Documented modules cover user management (list users, push users into an event, block a user's calenda
  name: Jifflenow REST API
  slug: jifflenow-rest-api
artifact_total: 7
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.cvent.com/en/trust
- group: auth
  href: https://artifacts.apis.io/jifflenow/security/jifflenow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jifflenow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jifflenow/security/jifflenow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jifflenow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jifflenow.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cvent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cvent.com/docs/legacy-api/jifflenow-api/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cvent.com/docs/legacy-api/jifflenow-api/api-request-response
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cvent.com/docs/legacy-api/jifflenow-api/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.cvent.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cvent.com/en/event-management-software/cvent-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cvent.com/en/company/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cvent.com/en/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cvent.com
- group: auth
  href: https://artifacts.apis.io/jifflenow/authentication/jifflenow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jifflenow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jifflenow/scopes/jifflenow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jifflenow-scopes.yml
- group: design
  href: https://artifacts.apis.io/jifflenow/conventions/jifflenow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jifflenow-conventions.yml
- group: design
  href: https://artifacts.apis.io/jifflenow/errors/jifflenow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jifflenow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jifflenow/lifecycle/jifflenow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jifflenow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jifflenow/data-model/jifflenow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jifflenow-data-model.yml
- group: start
  href: https://artifacts.apis.io/jifflenow/sandbox/jifflenow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jifflenow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/jifflenow/conformance/jifflenow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jifflenow-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/jifflenow/plans/jifflenow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jifflenow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jifflenow/rate-limits/jifflenow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jifflenow-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/jifflenow/packages/jifflenow-packages.yml
  title: ''
  type: Packages
  url: packages/jifflenow-packages.yml
- group: agent
  href: https://artifacts.apis.io/jifflenow/llms/jifflenow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jifflenow-llms.txt
created: '2026-07-17'
description: 'Jifflenow is a B2B meeting automation and scheduling platform for trade shows, conferences, and corporate events, now part of Cvent (acquired 2021) as Cvent Jifflenow. It lets sales and event teams request, approve, and confirm meetings before attendees arrive on the show floor, with automated routing and notifications, a unified calendar that combines customer meetings and internal staff activities, on-site mobile check-in and no-show tracking, and reporting dashboards that tie meeting volume and outcomes back to pipeline. It integrates with Salesforce (native CRM sync of accounts, opportunities, campaigns, and leads), Outlook, and iCapture badge scanning. The standalone jifflenow.com now redirects to Cvent, but the Jifflenow REST API remains live and publicly documented on the acquirer''s developer portal at developers.cvent.com under its legacy-API section: roughly twenty JSON operations over events, meetings, sessions, meeting types, users, calendar blocks, event topics,
  badge-scan ingestion, and shared meeting links, served from a per-tenant https://<companyname>.jifflenow.com/api host and secured with OAuth 2.0 client credentials. No OpenAPI, SDK, webhook surface, or agent surface is published for it.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jifflenow.png
layout: provider
modified: '2026-08-13'
name: Jifflenow
nav: Providers
network: true
overview: 'Jifflenow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Event, Meetings, and Scheduling.


  Jifflenow''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, sandbox, and 18 more developer resources.'
plans:
- name: Jifflenow Plans Pricing
  plan_count: 0
  slug: jifflenow-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Jifflenow Rate Limits
  slug: jifflenow-rate-limits
scopes:
- name: Jifflenow Scopes
  scope_count: 1
  slug: jifflenow-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    base: 30.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 33.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jifflenow/jifflenow-2026-07-25T223147.png
security:
- kind: authentication
  name: Jifflenow Authentication
  slug: jifflenow-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Jifflenow Domain Security
  slug: jifflenow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jifflenow Trust Center
  slug: jifflenow-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR
slug: jifflenow
tags:
- Company
- Automation
- Event
- Meetings
- Scheduling
- Event Marketing
- B2B
- Sales
- Trade Shows
- Meeting Automation
- Appointments
- Badge Scanning
website: https://www.jifflenow.com
---
