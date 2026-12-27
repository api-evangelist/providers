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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LaunchNotes is a release communication platform for sharing changelogs, roadmaps, and deprecation notices. The platform exposes an extensible API documented through its Help Center for integrating rel
  name: LaunchNotes
  slug: launchnotes
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/launchnotes/plans/launchnotes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchnotes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/launchnotes/rate-limits/launchnotes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/launchnotes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/launchnotes/finops/launchnotes-finops.yml
  title: ''
  type: FinOps
  url: finops/launchnotes-finops.yml
- group: auth
  href: https://artifacts.apis.io/launchnotes/security/launchnotes-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/launchnotes-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/launchnotes/security/launchnotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchnotes-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/launchnotes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/launchnotes
- group: company
  title: ''
  type: Website
  url: https://www.launchnotes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.launchnotes.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.launchnotes.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.launchnotes.com/blog
- group: other
  title: ''
  type: X
  url: https://x.com/launchnotes
- group: build
  title: ''
  type: Integrations
  url: https://www.launchnotes.com/integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/launchnotes/mcp-server-guide
created: '2026-03-29'
description: LaunchNotes is a release communication platform for sharing changelogs, roadmaps, and deprecation notices. The platform helps product, engineering, and customer-facing teams coordinate launches, communicate releases, and notify customers about deprecations through a structured publishing workflow and an extensible API.
finops:
- has_sources: false
  method: generated
  name: LaunchNotes Finops
  primary_unit: request
  service_category: API
  slug: launchnotes-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/launchnotes.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.launchnotes.com over HTTP.
  name: LaunchNotes MCP Server
  slug: launchnotes
modified: '2026-04-28'
name: LaunchNotes
nav: Providers
network: true
overview: 'LaunchNotes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Changelog, Communications, Deprecation, Product, and Release Notes.


  LaunchNotes'' developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: LaunchNotes Plans Pricing
  plan_count: 3
  slug: launchnotes-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: LaunchNotes Rate Limits
  slug: launchnotes-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 17.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchnotes/launchnotes-2026-06-20T184332.png
security:
- kind: domain-security
  name: LaunchNotes Domain Security
  slug: launchnotes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: LaunchNotes Trust Center
  slug: launchnotes-trust-center
  summary_line: SOC 2, ISO 27001
slug: launchnotes
tags:
- Changelog
- Communications
- Deprecation
- Product
- Release Notes
- Roadmaps
website: https://www.launchnotes.com/
---
