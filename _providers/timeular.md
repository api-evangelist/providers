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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 1
  name: Timeular Agentic Access
  operation_count: 52
  slug: timeular-agentic-access
  summary_line: 52 operations · 36 acting · 1 human-in-the-loop
api_count: 11
apis:
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Activities API from Timeular — 3 operation(s) for activities.
  name: Timeular Activities API
  slug: timeular-activities-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Authentication API from Timeular — 3 operation(s) for authentication.
  name: Timeular Authentication API
  slug: timeular-authentication-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Current Tracking API from Timeular — 3 operation(s) for current tracking.
  name: Timeular Current Tracking API
  slug: timeular-current-tracking-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Folders API from Timeular — 4 operation(s) for folders.
  name: Timeular Folders API
  slug: timeular-folders-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Leaves API from Timeular — 6 operation(s) for leaves.
  name: Timeular Leaves API
  slug: timeular-leaves-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Members API from Timeular — 2 operation(s) for members.
  name: Timeular Members API
  slug: timeular-members-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Reports API from Timeular — 1 operation(s) for reports.
  name: Timeular Reports API
  slug: timeular-reports-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Tags & Mentions API from Timeular — 5 operation(s) for tags & mentions.
  name: Timeular Tags & Mentions API
  slug: timeular-tags-mentions-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Time Entries API from Timeular — 3 operation(s) for time entries.
  name: Timeular Time Entries API
  slug: timeular-time-entries-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Users API from Timeular — 2 operation(s) for users.
  name: Timeular Users API
  slug: timeular-users-api
- baseURL: https://api.early.app/api/v4
  baseurl_source: declared
  description: The Webhooks API from Timeular — 3 operation(s) for webhooks.
  name: Timeular Webhooks API
  slug: timeular-webhooks-api
artifact_total: 31
asyncapis:
- description: Event surface derived from the EARLY (Timeular) public webhook API. Consumers subscribe a publicly reachable HTTPS target URL to a named event via POST /api/v4/webhooks/subscription; EARLY delivers th
  name: EARLY (Timeular) Webhooks
  slug: timeular-early-asyncapi
collections:
- collection_type: open
  name: EARLY (Timeular) Public Activities API
  slug: open-timeular-activities-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Authentication API
  slug: open-timeular-authentication-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Current Tracking API
  slug: open-timeular-current-tracking-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Folders API
  slug: open-timeular-folders-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Leaves API
  slug: open-timeular-leaves-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Members API
  slug: open-timeular-members-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Reports API
  slug: open-timeular-reports-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Tags & Mentions API
  slug: open-timeular-tags-mentions-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Time Entries API
  slug: open-timeular-time-entries-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Users API
  slug: open-timeular-users-api
- collection_type: open
  name: EARLY (Timeular) Public Activities Webhooks API
  slug: open-timeular-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/timeular/overlays/timeular-early-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/timeular-early-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.early.app/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.early.app/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.early.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.early.app/
- group: operate
  title: ''
  type: Support
  url: https://support.early.app/en/
- group: company
  title: ''
  type: Blog
  url: https://early.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://early.app/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://product.early.app/register
- group: start
  title: ''
  type: Login
  url: https://product.early.app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://early.app/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/timeular
- group: company
  title: ''
  type: Website
  url: https://early.app/
- group: agent
  href: https://artifacts.apis.io/timeular/mcp/timeular-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/timeular-mcp.yml
- group: agent
  href: https://artifacts.apis.io/timeular/llms/timeular-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timeular-llms.txt
- group: design
  href: https://artifacts.apis.io/timeular/lifecycle/timeular-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/timeular-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/timeular/well-known/timeular-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timeular-well-known.yml
- group: auth
  href: https://artifacts.apis.io/timeular/security/timeular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timeular-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/timeular/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/timeular/webhooks/timeular-early-webhooks.yml
  title: ''
  type: Webhooks
  url: webhooks/timeular-early-webhooks.yml
created: '2026-07-17'
description: Timeular (now branded EARLY) is a time-tracking company whose apps and physical tracking device help individuals and teams capture where their time goes. Its public REST API — hosted at api.early.app — lets developers manage activities, start and stop live tracking, create and query time entries over date ranges, generate reports, organize tags and mentions, administer folders, users and leave, and subscribe to webhooks for time-tracking and leave events. Authentication uses an API Key and API Secret exchanged for a short-lived Bearer Access Token. The API is versioned in the URI path (V4 is current; V3 and V2 remain available) and is published as a public Postman collection. Timeular is backed by Speedinvest.
image: https://content.pstmn.io/b2851088-5dea-4fb1-9fc8-ba83d3c33bc2/RUFSTFktV09SRE1BUkstREFSSy1HUkVFTi1QUklNQVJZLnBuZw==
layout: provider
modified: '2026-07-21'
name: Timeular
nav: Providers
network: true
overview: 'Timeular is listed with 11 APIs on the [APIs.io](https://apis.io/) network, including Activities API, Authentication API, Current Tracking API, and 8 more. Tagged areas include Company, Time Tracking, Productivity, Time Management, and Reporting.


  The Timeular catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Timeular''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 13 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Timeular API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: timeular-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.99
  coverage:
    artifact_dirs: 26
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 26.1
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/timeular/timeular-2026-08-17T082357.png
security:
- kind: authentication
  name: Timeular Authentication
  slug: timeular-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Timeular Domain Security
  slug: timeular-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Create and tag a time entry
  slug: timeular-log-and-tag-entry
  url: https://artifacts.apis.io/timeular/skills/timeular-log-and-tag-entry.md
- name: Report time over a date range
  slug: timeular-report-time
  url: https://artifacts.apis.io/timeular/skills/timeular-report-time.md
- name: Subscribe to time-tracking webhooks
  slug: timeular-subscribe-webhook
  url: https://artifacts.apis.io/timeular/skills/timeular-subscribe-webhook.md
- name: Track time with a live session
  slug: timeular-track-time
  url: https://artifacts.apis.io/timeular/skills/timeular-track-time.md
slug: timeular
tags:
- Company
- Time Tracking
- Productivity
- Time Management
- Reporting
- Team Management
- Webhook
- Software-as-a-Service
website: https://early.app/
---
