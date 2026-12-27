---
access_model:
  confidence: medium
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Publinio Agentic Access
  operation_count: 14
  slug: publinio-com-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.publinio.com/v1
  baseurl_source: declared
  description: The Brands API from Publinio — 8 operation(s) for brands.
  name: Publinio Brands API
  slug: publinio-com-brands-api
- baseURL: https://api.publinio.com/v1
  baseurl_source: declared
  description: The Posts API from Publinio — 3 operation(s) for posts.
  name: Publinio Posts API
  slug: publinio-com-posts-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/publinio-com/capabilities/publinio-com-capability-edges.yml
  title: Publinio Business Capability Map
  type: CapabilityMap
  url: capabilities/publinio-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/publinio-com/agentic-access/publinio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publinio-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/publinio-com/plans/publinio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publinio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/publinio-com/rules/publinio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/publinio-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/publinio-com/changelog/publinio-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/publinio-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/publinio-com/conventions/publinio-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/publinio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/publinio-com/conventions/publinio-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/publinio-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/publinio-com/errors/publinio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/publinio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/publinio-com/conformance/publinio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publinio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publinio-com/llms/publinio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publinio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/publinio-com/well-known/publinio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publinio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/publinio-com/hosts/publinio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publinio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/publinio-com/vendors/publinio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/publinio-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publinio.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://publinio.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publinio.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://publinio.com/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://publinio.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://publinio.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://publinio.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.publinio.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.publinio.com/guides
- group: auth
  href: https://artifacts.apis.io/publinio-com/authentication/publinio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publinio-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/publinio-com/security/publinio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publinio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publinio.com/
created: '2026-11-22'
description: Publinio is an all‑in‑one social media workspace that lets teams plan, create, schedule, and publish content across multiple platforms. It offers AI‑driven content generation, brand‑DNA management, workflow automation, and detailed analytics. Users can connect Instagram, Facebook, TikTok, LinkedIn, YouTube, Threads, Pinterest, and X, plus integrations with Telegram, Mastodon, WordPress, and more. Publinio provides API and MCP access on every plan, with usage limits and credit‑based AI features.
image: https://www.publinio.com/og-image-14cf4e7ca52e.png
layout: provider
modified: '2026-11-22'
name: Publinio
nav: Providers
network: true
overview: 'Publinio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Brands API and Posts API. Tagged areas include Social Media, Artificial Intelligence, Automation, Analytics, and Integration.


  The Publinio catalog on APIs.io includes 1 Spectral governance ruleset.


  Publinio''s developer surface includes changelog, documentation, engineering blog, pricing, getting-started guide, authentication, and 19 more developer resources.'
plans:
- name: Publinio Plans Pricing
  plan_count: 4
  slug: publinio-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Publinio API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 5
  slug: publinio-com-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.98
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Publinio Authentication
  slug: publinio-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Publinio Domain Security
  slug: publinio-com-domain-security
  summary_line: TLSv1.3
slug: publinio-com
tags:
- Social Media
- Artificial Intelligence
- Automation
- Analytics
- Integration
website: https://publinio.com/
---
