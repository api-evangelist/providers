---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Heap Agentic Access
  operation_count: 5
  slug: heap-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 2
apis:
- description: The Heap Server-Side API allows developers to send track, identify, and add user properties events to Heap from backend servers. It supports sending custom events and user properties that cannot be ca
  name: Heap Server-Side API
  slug: server-side-api
- description: The Heap Track API enables developers to send custom track events from server-side applications to Heap. Each event includes an identity, event name, and optional properties. This API is used to captu
  name: Heap Track API
  slug: track-api
- description: The Heap Identify API allows developers to associate a user identity with Heap's automatically captured data from the server side. This enables linking anonymous user sessions to known user identities
  name: Heap Identify API
  slug: identify-api
- description: The Heap Add User Properties API enables developers to attach custom properties to user profiles from server-side applications. These properties can include attributes such as subscription tier, accou
  name: Heap Add User Properties API
  slug: add-user-properties-api
- description: The Heap Add Account Properties API allows developers to attach custom properties to account-level profiles from server-side applications. This is used for B2B analytics scenarios where users belong t
  name: Heap Add Account Properties API
  slug: add-account-properties-api
- baseURL: https://heapanalytics.com
  baseurl_source: spec
  description: The Add Account Properties API from Heap — 1 operation(s) for add account properties.
  name: Heap Add Account Properties API
  slug: heap-add-account-properties-api
- baseURL: https://heapanalytics.com
  baseurl_source: spec
  description: The Add User Properties API from Heap — 1 operation(s) for add user properties.
  name: Heap Add User Properties API
  slug: heap-add-user-properties-api
- baseURL: https://heapanalytics.com
  baseurl_source: spec
  description: The Identify API from Heap — 1 operation(s) for identify.
  name: Heap Identify API
  slug: heap-identify-api
- baseURL: https://heapanalytics.com
  baseurl_source: spec
  description: The Track API from Heap — 1 operation(s) for track.
  name: Heap Track API
  slug: heap-track-api
- baseURL: https://partner.example.com
  baseurl_source: spec
  description: 'Partner-registered webhook endpoints invoked by Heap. The only documented action type is `segment.users.sync`, which delivers delta adds/removes for a Heap behavioral segment. Signature verification: '
  name: Heap Webhooks API
  slug: heap-webhooks-api
artifact_total: 40
collections:
- collection_type: open
  name: Heap Server-Side Add Account Properties API
  slug: open-heap-add-account-properties-api
- collection_type: open
  name: Heap Server-Side Add Account Properties Add User Properties API
  slug: open-heap-add-user-properties-api
- collection_type: open
  name: Heap Server-Side Add Account Properties Identify API
  slug: open-heap-identify-api
- collection_type: open
  name: Heap Server-Side Add Account Properties Track API
  slug: open-heap-track-api
- collection_type: open
  name: Heap Server-Side Add Account Properties Webhooks API
  slug: open-heap-webhooks-api
- collection_type: open
  name: Heap Partner Webhooks (Data-out API)
  slug: open-heap-webhooks
- collection_type: open
  name: Heap Server-Side API
  slug: open-heap
common:
- group: commercial
  href: https://artifacts.apis.io/heap/plans/heap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heap/rate-limits/heap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/heap/finops/heap-finops.yml
  title: ''
  type: FinOps
  url: finops/heap-finops.yml
- group: other
  href: https://artifacts.apis.io/heap/capabilities/heap-capability-edges.yml
  title: Heap Business Capability Map
  type: CapabilityMap
  url: capabilities/heap-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heap/agentic-access/heap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/heap/security/heap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heap/security/heap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heap-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heap-inc-
- group: company
  title: ''
  type: Website
  url: https://www.heap.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.heap.io
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.heap.io/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.heap.io/reference/authentication
- group: company
  title: ''
  type: Blog
  url: https://www.heap.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heap.io/pricing
- group: start
  title: ''
  type: Login
  url: https://heapanalytics.com/app/login
- group: start
  title: ''
  type: Signup
  url: https://heapanalytics.com/signup
- group: operate
  title: ''
  type: Support
  url: https://help.heap.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heap.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heap.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.heap.io
- group: build
  title: ''
  type: Integrations
  url: https://www.heap.io/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.heap.io/llms.txt
created: '2026-03-26'
description: Heap is a digital analytics platform that automatically captures every user interaction on web and mobile applications without requiring manual event tracking code. It provides product analytics, session replay, and behavioral data science capabilities to help teams understand user behavior and improve digital experiences.
features:
- 'Free: 10K monthly sessions, 6 months history, SSO'
- 'Growth: custom sessions, Sense AI Assistant, 12 months history'
- 'Pro: account analytics, engagement matrix, session replay add-on'
- 'Premier: data warehouse integration, region-specific storage, dedicated CSM'
- Auto-capture for click/page-view tracking
- Define events retroactively
- Funnels, retention, paths analysis
- Account-based analytics (Pro+)
- Behavioral cohorts
- REST API at heapanalytics.com/api
- 'Track API: high-throughput (auto-scales)'
- 'REST: 60 req/min/project'
- 'Bulk identify: 1,000 users/request'
- Webhooks for cohorts and segments
- Acquired by Contentsquare (2023)
- OAuth + API tokens
finops:
- has_sources: true
  method: generated
  name: Heap Finops
  primary_unit: ''
  service_category: Product Analytics
  slug: heap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heap.png
layout: provider
modified: '2026-05-30'
name: Heap
nav: Providers
network: true
overview: 'Heap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Add Account Properties API, Add User Properties API, Identify API, and 7 more. Tagged areas include Analytics, Auto Capture, Digital Analytics, Product Analytics, and Session Replay.


  The Heap catalog on APIs.io includes 1 Spectral governance ruleset.


  Heap''s developer surface includes documentation, getting-started guide, authentication, engineering blog, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: Heap Plans Pricing
  plan_count: 4
  slug: heap-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Heap Rate Limits
  slug: heap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Heap API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: heap-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 48.9
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/heap/heap-2026-06-20T182602.png
security:
- kind: domain-security
  name: Heap Domain Security
  slug: heap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Heap Trust Center
  slug: heap-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
slug: heap
tags:
- Analytics
- Auto Capture
- Digital Analytics
- Product Analytics
- Session Replay
- User Behavior
website: https://www.heap.io
---
