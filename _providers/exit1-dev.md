---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://us-central1-exit1-dev.cloudfunctions.net/publicApi
  baseurl_source: declared
  description: The Checks API from Exit1.dev — 3 operation(s) for checks.
  name: Exit1.dev Checks API
  slug: exit1-dev-checks-api
- baseURL: https://us-central1-exit1-dev.cloudfunctions.net/publicApi
  baseurl_source: declared
  description: The History API from Exit1.dev — 1 operation(s) for history.
  name: Exit1.dev History API
  slug: exit1-dev-history-api
- baseURL: https://us-central1-exit1-dev.cloudfunctions.net/publicApi
  baseurl_source: declared
  description: The Statistics API from Exit1.dev — 1 operation(s) for statistics.
  name: Exit1.dev Statistics API
  slug: exit1-dev-statistics-api
artifact_total: 8
asyncapis:
- description: ''
  name: Exit1 Dev Webhooks
  slug: exit1-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/exit1-dev/capabilities/exit1-dev-capability-edges.yml
  title: Exit1.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/exit1-dev-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/exit1-dev/rate-limits/exit1-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exit1-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exit1-dev/plans/exit1-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exit1-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/exit1-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exit1-dev/asyncapi/exit1-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/exit1-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/exit1-dev/data-model/exit1-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exit1-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/exit1-dev/authentication/exit1-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exit1-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/exit1-dev/errors/exit1-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exit1-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/exit1-dev/llms/exit1-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exit1-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/exit1-dev/well-known/exit1-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exit1-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/exit1-dev/hosts/exit1-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exit1-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/exit1-dev/vendors/exit1-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exit1-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.exit1.dev/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://exit1.dev/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exit1.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://exit1.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mopra
- group: company
  title: ''
  type: Blog
  url: https://exit1.dev/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.exit1.dev/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exit1.dev/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exit1.dev/
- group: auth
  href: https://artifacts.apis.io/exit1-dev/security/exit1-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exit1-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exit1.dev/
created: '2026-11-07'
description: Exit1.dev provides free uptime monitoring with checks down to 15 seconds, live probe streaming, and API/MCP access. It offers 50 free monitors, no credit card required, and paid plans starting at $3/mo with 1‑minute checks, SMS alerts, and extended retention. The service includes SSL monitoring, status pages, and a developer-friendly API for integration.
image: https://exit1.dev/opengraph-image?33f14f48c17ee96d
layout: provider
modified: '2026-11-07'
name: Exit1.dev
nav: Providers
network: true
overview: 'Exit1.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Checks API, History API, and Statistics API. Tagged areas include Company, Monitoring, Uptime, and Free.


  The Exit1.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Exit1.dev''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Exit1.dev Plans Pricing
  plan_count: 4
  slug: exit1-dev-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 11
  name: Exit1.dev Rate Limits
  slug: exit1-dev-rate-limits
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 46.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 63.6
    developer_ergonomics: 48.1
    discoverability: 64.3
    operational_transparency: 45.2
  previous_composite: 45.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Exit1.dev Authentication
  slug: exit1-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Exit1.dev Domain Security
  slug: exit1-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exit1-dev
tags:
- Company
- Monitoring
- Uptime
- Free
website: https://exit1.dev/
---
