---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 3
  name: OpenRush Agentic Access
  operation_count: 87
  slug: openrush-com-agentic-access
  summary_line: 87 operations · 54 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The admin API from OpenRush — 13 operation(s) for admin.
  name: OpenRush Admin API
  slug: openrush-com-admin-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The billing API from OpenRush — 6 operation(s) for billing.
  name: OpenRush Billing API
  slug: openrush-com-billing-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The connections API from OpenRush — 6 operation(s) for connections.
  name: OpenRush Connections API
  slug: openrush-com-connections-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The me API from OpenRush — 8 operation(s) for me.
  name: OpenRush Me API
  slug: openrush-com-me-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The meta API from OpenRush — 4 operation(s) for meta.
  name: OpenRush Meta API
  slug: openrush-com-meta-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The monitoring API from OpenRush — 9 operation(s) for monitoring.
  name: OpenRush Monitoring API
  slug: openrush-com-monitoring-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The team API from OpenRush — 8 operation(s) for team.
  name: OpenRush Team API
  slug: openrush-com-team-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The tools API from OpenRush — 18 operation(s) for tools.
  name: OpenRush Tools API
  slug: openrush-com-tools-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The Webhooks API from OpenRush — 1 operation(s) for webhooks.
  name: OpenRush Webhooks API
  slug: openrush-com-webhooks-api
- baseURL: https://api.openrush.com
  baseurl_source: declared
  description: The websites API from OpenRush — 6 operation(s) for websites.
  name: OpenRush Websites API
  slug: openrush-com-websites-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/openrush-com/capabilities/openrush-com-capability-edges.yml
  title: OpenRush Business Capability Map
  type: CapabilityMap
  url: capabilities/openrush-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openrush-com/agentic-access/openrush-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openrush-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openrush-com/rate-limits/openrush-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openrush-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openrush-com/plans/openrush-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openrush-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openrush-com/rules/openrush-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openrush-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openrush-com/json-ld/openrush-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openrush-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openrush-com/vocabulary/openrush-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openrush-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openrush-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openrush-com/data-model/openrush-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openrush-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/openrush-com/authentication/openrush-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openrush-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/openrush-com/errors/openrush-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openrush-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openrush-com/conformance/openrush-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openrush-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openrush-com/well-known/openrush-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openrush-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openrush-com/hosts/openrush-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openrush-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openrush-com/vendors/openrush-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openrush-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openrush.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openrush.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openrush.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openrush.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.openrush.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.openrush.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.openrush.com/docs/api-reference/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openrush.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/openrush-com/security/openrush-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrush-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openrush.com/
created: '2026-11-19'
description: OpenRush provides an agent‑native marketing data API that delivers clean facts on competitors, keyword research, SERP snapshots, backlink analysis, site audits, and search visibility tracking. It connects to Google Analytics, Search Console, and Google Ads so AI agents can read owned performance data alongside market data covering 8 billion keywords and 1.3 billion websites. The service is used by marketers and founders to integrate SEO and advertising insights into AI workflows.
image: https://www.openrush.com/opengraph-image?e0e97be6e5331f80
json_schemas:
- name: AdPerformanceRequest
  property_count: 9
  slug: openrush-com-ad-performance-request
- name: AutoRechargeSettingsResponse
  property_count: 15
  slug: openrush-com-auto-recharge-settings-response
- name: BacklinkGapRequest
  property_count: 8
  slug: openrush-com-backlink-gap-request
- name: BacklinksRequest
  property_count: 7
  slug: openrush-com-backlinks-request
- name: CreateMonitorRequest
  property_count: 15
  slug: openrush-com-create-monitor-request
- name: UsageLogPublic
  property_count: 16
  slug: openrush-com-usage-log-public
jsonld:
- class_count: 71
  name: Openrush Com Context
  property_count: 181
  slug: openrush-com-context
layout: provider
modified: '2026-11-19'
name: OpenRush
nav: Providers
network: true
overview: 'OpenRush publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Admin API, Billing API, Connections API, and 7 more. Tagged areas include Marketing Intelligence, SEO, AI Agents, Data API, and Competitor Analysis.


  The OpenRush catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenRush''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, and 20 more developer resources.'
plans:
- name: OpenRush Plans Pricing
  plan_count: 1
  slug: openrush-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: OpenRush Rate Limits
  slug: openrush-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: OpenRush API Rules
  rule_count: 39
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 9
  slug: openrush-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 53.8
    developer_ergonomics: 41.3
    discoverability: 66.1
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenRush Authentication
  slug: openrush-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OpenRush Domain Security
  slug: openrush-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: openrush-com-create-monitor
  slug: openrush-com-create-monitor
  url: https://artifacts.apis.io/openrush-com/skills/openrush-com-create-monitor.md
- name: openrush-com-google-connection-setup
  slug: openrush-com-google-connection-setup
  url: https://artifacts.apis.io/openrush-com/skills/openrush-com-google-connection-setup.md
- name: openrush-com-request-beta-access
  slug: openrush-com-request-beta-access
  url: https://artifacts.apis.io/openrush-com/skills/openrush-com-request-beta-access.md
- name: openrush-com-setup-payment
  slug: openrush-com-setup-payment
  url: https://artifacts.apis.io/openrush-com/skills/openrush-com-setup-payment.md
slug: openrush-com
tags:
- Marketing Intelligence
- SEO
- AI Agents
- Data API
- Competitor Analysis
website: https://openrush.com/
---
