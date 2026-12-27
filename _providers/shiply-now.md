---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Shiply Agentic Access
  operation_count: 30
  slug: shiply-now-agentic-access
  summary_line: 30 operations · 22 acting
api_count: 1
apis:
- baseURL: https://shiply.now
  baseurl_source: declared
  description: The Auth API from Shiply — 4 operation(s) for auth.
  name: Shiply Auth API
  slug: shiply-now-auth-api
- baseURL: https://shiply.now
  baseurl_source: declared
  description: The Custom Domains API from Shiply — 6 operation(s) for custom domains.
  name: Shiply Custom Domains API
  slug: shiply-now-custom-domains-api
- baseURL: https://shiply.now
  baseurl_source: declared
  description: The Domains API from Shiply — 3 operation(s) for domains.
  name: Shiply Domains API
  slug: shiply-now-domains-api
- baseURL: https://shiply.now
  baseurl_source: declared
  description: The Publish API from Shiply — 8 operation(s) for publish.
  name: Shiply Publish API
  slug: shiply-now-publish-api
- baseURL: https://shiply.now
  baseurl_source: declared
  description: The Publishes API from Shiply — 1 operation(s) for publishes.
  name: Shiply Publishes API
  slug: shiply-now-publishes-api
- baseURL: https://shiply.now
  baseurl_source: declared
  description: The Sites API from Shiply — 2 operation(s) for sites.
  name: Shiply Sites API
  slug: shiply-now-sites-api
- baseURL: https://shiply.now
  baseurl_source: declared
  description: The Variables API from Shiply — 2 operation(s) for variables.
  name: Shiply Variables API
  slug: shiply-now-variables-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/shiply-now/capabilities/shiply-now-capability-edges.yml
  title: Shiply Business Capability Map
  type: CapabilityMap
  url: capabilities/shiply-now-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shiply-now/agentic-access/shiply-now-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shiply-now-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shiply-now/rate-limits/shiply-now-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shiply-now-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shiply-now/plans/shiply-now-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shiply-now-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shiply-now/rules/shiply-now-rules.yml
  title: ''
  type: Spectral
  url: rules/shiply-now-rules.yml
- group: build
  href: https://artifacts.apis.io/shiply-now/cli/shiply-now-cli.yml
  title: ''
  type: CLI
  url: cli/shiply-now-cli.yml
- group: auth
  href: https://artifacts.apis.io/shiply-now/authentication/shiply-now-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shiply-now-authentication.yml
- group: design
  href: https://artifacts.apis.io/shiply-now/errors/shiply-now-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shiply-now-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shiply-now/conformance/shiply-now-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shiply-now-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shiply-now/llms/shiply-now-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shiply-now-llms.txt
- group: agent
  href: https://artifacts.apis.io/shiply-now/well-known/shiply-now-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shiply-now-well-known.yml
- group: other
  href: https://artifacts.apis.io/shiply-now/hosts/shiply-now-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shiply-now-hosts.yml
- group: other
  href: https://artifacts.apis.io/shiply-now/vendors/shiply-now-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shiply-now-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://shiply.now/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://shiply.now/changelog
- group: company
  title: ''
  type: Blog
  url: https://shiply.now/blog
- group: auth
  href: https://artifacts.apis.io/shiply-now/security/shiply-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiply-now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shiply.now/
- group: docs
  title: ''
  type: Documentation
  url: https://shiply.now/docs
- group: docs
  title: ''
  type: APIReference
  url: https://shiply.now/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://shiply.now/docs/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shiply.now/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shiply.now/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://shiply.now/status
created: '2026-11-24'
description: Shiply provides an AI‑driven backend that lets agents publish static sites with a single HTTP call, no account required. It offers anonymous hosting, automatic expiration, and optional persistent sites via API keys. Operated by Stephen Ford in Australia, Shiply aims to remove human‑centric sign‑up flows, enabling rapid deployment for AI agents and developers.
image: https://shiply.now/og.png
layout: provider
modified: '2026-11-24'
name: Shiply
nav: Providers
network: true
overview: 'Shiply publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Custom Domains API, Domains API, and 4 more. Tagged areas include Artificial Intelligence, Hosting, Static Sites, Anonymous Publishing, and Serverless.


  The Shiply catalog on APIs.io includes 1 Spectral governance ruleset.


  Shiply''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, documentation, API reference, and 17 more developer resources.'
plans:
- name: Shiply Plans Pricing
  plan_count: 4
  slug: shiply-now-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Shiply Rate Limits
  slug: shiply-now-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Shiply API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 2
  slug: shiply-now-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 46.3
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Shiply Authentication
  slug: shiply-now-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shiply Domain Security
  slug: shiply-now-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shiply-now
tags:
- Artificial Intelligence
- Hosting
- Static Sites
- Anonymous Publishing
- Serverless
website: https://shiply.now/
---
