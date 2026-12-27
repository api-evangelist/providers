---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Arcjet Agentic Access
  operation_count: 2
  slug: arcjet-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: The primary, supported interface to Arcjet. SDKs ship for Node.js, Next.js, Bun, Deno, SvelteKit, NestJS, Remix, Astro, React Router, Fastify, and Python, each wrapping the Connect/gRPC Decide protoco
  name: Arcjet SDKs
  slug: arcjet-sdks
- baseURL: https://decide.arcjet.com
  baseurl_source: declared
  description: The Decide API from Arcjet — 1 operation(s) for decide.
  name: Arcjet Decide API
  slug: arcjet-decide-api
- baseURL: https://decide.arcjet.com
  baseurl_source: declared
  description: The Report API from Arcjet — 1 operation(s) for report.
  name: Arcjet Report API
  slug: arcjet-report-api
artifact_total: 15
collections:
- collection_type: open
  name: Arcjet Decide API
  slug: open-arcjet-decide-api
- collection_type: open
  name: Arcjet Decide Report API
  slug: open-arcjet-report-api
- collection_type: open
  name: Arcjet Decide API
  slug: open-arcjet
common:
- group: company
  title: ''
  type: Blog
  url: https://arcjet.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://arcjet.com/blog/atom
- group: other
  href: https://artifacts.apis.io/arcjet/capabilities/arcjet-capability-edges.yml
  title: Arcjet Business Capability Map
  type: CapabilityMap
  url: capabilities/arcjet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/arcjet/agentic-access/arcjet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcjet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arcjet/security/arcjet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcjet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcjet/security/arcjet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcjet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arcjet/authentication/arcjet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcjet-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arcjet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arcjet
- group: company
  title: ''
  type: Website
  url: https://arcjet.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcjet.com
- group: commercial
  href: https://artifacts.apis.io/arcjet/plans/arcjet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcjet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arcjet/rate-limits/arcjet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcjet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcjet/finops/arcjet-finops.yml
  title: ''
  type: FinOps
  url: finops/arcjet-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arcjet/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arcjet/arcjet-plugin
created: '2026-06-20'
description: Arcjet is a security-as-code platform for developers, delivering rate limiting, bot detection, email validation, sensitive-information detection, and a Shield WAF as building blocks embedded directly in application code via SDKs. The SDK is the primary interface; it runs a local WebAssembly analysis module and calls Arcjet's Decide service - a Connect/gRPC (protobuf) decision API at decide.arcjet.com - for stateful decisions like rate limiting and advanced bot detection.
finops:
- has_sources: true
  method: generated
  name: Arcjet Finops
  primary_unit: ''
  service_category: Security
  slug: arcjet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arcjet.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.arcjet.com over HTTP.
  name: Arcjet MCP Server
  slug: arcjet
modified: '2026-10-06'
name: Arcjet
nav: Providers
network: true
overview: 'Arcjet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Decide API, Report API, and 1 more. Tagged areas include Security, Rate Limiting, Bot Detection, WAF, and Developer Security.


  The Arcjet catalog on APIs.io includes 1 Spectral governance ruleset.


  Arcjet''s developer surface includes engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: Arcjet Plans Pricing
  plan_count: 5
  slug: arcjet-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Arcjet Rate Limits
  slug: arcjet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Arcjet API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: arcjet-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 44.7
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arcjet/arcjet-2026-06-20T172415.png
security:
- kind: authentication
  name: Arcjet Authentication
  slug: arcjet-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Arcjet Domain Security
  slug: arcjet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arcjet Vulnerability Disclosure
  slug: arcjet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arcjet
tags:
- Security
- Rate Limiting
- Bot Detection
- WAF
- Developer Security
website: https://arcjet.com
---
