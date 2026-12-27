---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: half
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: LiveIntent Agentic Access
  operation_count: 20
  slug: liveintent-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 2
apis:
- description: Query LiveIntent publisher and advertiser reporting data. A single executeQuery endpoint accepts a report type, an absolute or dynamic date interval, a granularity of day, week, month or all, plus spl
  name: LiveIntent Reporting API
  slug: reporting
- description: LiveIntent's exchange-side real-time bidding integration for demand-side platforms. It implements a subset of the IAB OpenRTB API Specification 2.5 together with OpenRTB Native Ads 1.1 and 1.2, passin
  name: LiveIntent Programmatic Bidding API
  slug: programmatic-bidding
- baseURL: https://audiences.liveintent.com
  baseurl_source: declared
  description: This API reference describes how to interact with the Privacy Management API.
  name: LiveIntent API references API
  slug: liveintent-api-references-api
- baseURL: https://audiences.liveintent.com
  baseurl_source: declared
  description: The Audiences API from LiveIntent — 5 operation(s) for audiences.
  name: LiveIntent Audiences API
  slug: liveintent-audiences-api
- baseURL: https://audiences.liveintent.com
  baseurl_source: declared
  description: The Eventtrackers API from LiveIntent — 1 operation(s) for eventtrackers.
  name: LiveIntent Eventtrackers API
  slug: liveintent-eventtrackers-api
- baseURL: https://audiences.liveintent.com
  baseurl_source: declared
  description: Legacy endpoints for backward compatibility. These endpoints are deprecated and should not be used for new integrations.
  name: LiveIntent Legacy API
  slug: liveintent-legacy-api
- baseURL: https://audiences.liveintent.com
  baseurl_source: declared
  description: The Search API from LiveIntent — 2 operation(s) for search.
  name: LiveIntent Search API
  slug: liveintent-search-api
- baseURL: https://audiences.liveintent.com
  baseurl_source: declared
  description: The Trackers API from LiveIntent — 1 operation(s) for trackers.
  name: LiveIntent Trackers API
  slug: liveintent-trackers-api
- baseURL: https://audiences.liveintent.com
  baseurl_source: declared
  description: The Urltrackers API from LiveIntent — 1 operation(s) for urltrackers.
  name: LiveIntent Urltrackers API
  slug: liveintent-urltrackers-api
artifact_total: 23
asyncapis:
- description: ''
  name: Liveintent Events
  slug: liveintent-events
collections:
- collection_type: open
  name: Audiences API
  slug: open-liveintent-audiences
- collection_type: open
  name: LiveIntent Privacy Management API
  slug: open-liveintent-privacy
common:
- group: other
  href: https://artifacts.apis.io/liveintent/capabilities/liveintent-capability-edges.yml
  title: LiveIntent Business Capability Map
  type: CapabilityMap
  url: capabilities/liveintent-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/liveintent/agentic-access/liveintent-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liveintent-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/liveintent/authentication/liveintent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liveintent-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.liveintent.com
- group: company
  title: ''
  type: Blog
  url: https://www.liveintent.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.liveintent.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://support.liveintent.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://platform.liveintent.com/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liveintent.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LiveIntent
- group: build
  href: https://artifacts.apis.io/liveintent/packages/liveintent-packages.yml
  title: ''
  type: Packages
  url: packages/liveintent-packages.yml
- group: build
  href: https://artifacts.apis.io/liveintent/packages/liveintent-packages.yml
  title: ''
  type: SDKs
  url: packages/liveintent-packages.yml
- group: auth
  href: https://artifacts.apis.io/liveintent/security/liveintent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liveintent-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/liveintent/llms/liveintent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liveintent-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://support.liveintent.com/hc/en-us/sections/360009709692-LiveIntent-APIs
- group: start
  title: ''
  type: SignUp
  url: https://www.liveintent.com/get-started/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liveintent.com
- group: design
  href: https://artifacts.apis.io/liveintent/lifecycle/liveintent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liveintent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liveintent/conventions/liveintent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liveintent-conventions.yml
- group: design
  href: https://artifacts.apis.io/liveintent/errors/liveintent-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liveintent-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liveintent/conformance/liveintent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liveintent-conformance.yml
- group: design
  href: https://artifacts.apis.io/liveintent/data-model/liveintent-data-model.yml
  title: ''
  type: DataModel
  url: data-model/liveintent-data-model.yml
- group: start
  href: https://artifacts.apis.io/liveintent/sandbox/liveintent-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/liveintent-sandbox.yml
- group: build
  href: https://artifacts.apis.io/liveintent/cli/liveintent-cli.yml
  title: ''
  type: CLI
  url: cli/liveintent-cli.yml
- group: design
  href: https://artifacts.apis.io/liveintent/components/liveintent-components.yml
  title: ''
  type: Components
  url: components/liveintent-components.yml
- group: commercial
  href: https://artifacts.apis.io/liveintent/plans/liveintent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liveintent-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/liveintent/rate-limits/liveintent-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liveintent-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/liveintent/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/liveintent/overlays/liveintent-audiences-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liveintent-audiences-overlay.yaml
- group: other
  href: https://artifacts.apis.io/liveintent/overlays/liveintent-privacy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/liveintent-privacy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/liveintent/privacy/liveintent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liveintent-privacy-policy.yml
created: '2026-07-17'
description: LiveIntent is a people-based email marketing, advertising and identity platform serving more than 2,500 businesses. It connects marketers and publishers through email-native audience targeting, publisher inventory monetization (LiveTag and native ad blueprints), and identity resolution across the digital ecosystem, including its HIRO first-party data solution and email reactivation services. LiveIntent publishes four partner APIs — an Audiences API and a Privacy Management API, both backed by OpenAPI 3.0.0 definitions rendered through Redocly; a Reporting API for publisher and advertiser metrics; and a Programmatic Bidding API implementing a subset of IAB OpenRTB 2.5 with OpenRTB Native 1.1 and 1.2 — alongside the open-source LiveConnect first-party identity library (npm live-connect-js) and partner data integrations with Segment, Oracle, Adobe, Merkle and LiveRamp. All API access is bearer-token based and provisioned by a LiveIntent account team rather than self-service. LiveIntent
  has been acquired by Zeta Global. Backed by Battery Ventures and Bullpen Capital.
finops:
- has_sources: true
  method: derived
  name: LiveIntent Finops
  primary_unit: ''
  service_category: ''
  slug: liveintent-finops
  template: true
image: https://www.liveintent.com/favicon.ico
layout: provider
modified: '2026-08-12'
name: LiveIntent
nav: Providers
network: true
overview: 'LiveIntent publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including API references API, Audiences API, Eventtrackers API, and 6 more. Tagged areas include Company, Advertising, AdTech, Identity, and Email Marketing.


  The LiveIntent catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LiveIntent''s developer surface includes authentication, engineering blog, support, documentation, API reference, signup flow, sandbox, and 24 more developer resources.'
plans:
- name: LiveIntent Plans Pricing
  plan_count: 0
  slug: liveintent-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: LiveIntent Rate Limits
  slug: liveintent-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: LiveIntent API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 6
    warn: 4
  slug: liveintent-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.82
  coverage:
    artifact_dirs: 37
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 59.9
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liveintent/liveintent-2026-07-25T225352.png
security:
- kind: authentication
  name: LiveIntent Authentication
  slug: liveintent-authentication
  summary_line: apiKey/http · 1 scheme
- kind: domain-security
  name: LiveIntent Domain Security
  slug: liveintent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Create and populate a LiveIntent custom audience
  slug: liveintent-create-and-populate-audience
  url: https://artifacts.apis.io/liveintent/skills/liveintent-create-and-populate-audience.md
- name: Pull LiveIntent reporting data
  slug: liveintent-pull-reporting-data
  url: https://artifacts.apis.io/liveintent/skills/liveintent-pull-reporting-data.md
- name: Search LiveIntent audiences with the filter tree
  slug: liveintent-search-audiences
  url: https://artifacts.apis.io/liveintent/skills/liveintent-search-audiences.md
- name: Submit a LiveIntent data subject request
  slug: liveintent-submit-privacy-request
  url: https://artifacts.apis.io/liveintent/skills/liveintent-submit-privacy-request.md
slug: liveintent
tags:
- Company
- Advertising
- AdTech
- Identity
- Email Marketing
- Audiences
- Publishers
- Marketers
- Data
website: https://www.liveintent.com
---
