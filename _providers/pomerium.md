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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pomerium is an identity-aware reverse proxy that enables secure, zero-trust access to internal applications without a VPN.
  name: Pomerium
  slug: pomerium
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/pomerium/plans/pomerium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pomerium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pomerium/rate-limits/pomerium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pomerium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pomerium/finops/pomerium-finops.yml
  title: ''
  type: FinOps
  url: finops/pomerium-finops.yml
- group: auth
  href: https://artifacts.apis.io/pomerium/security/pomerium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pomerium-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pomerium-inc
- group: company
  title: ''
  type: Website
  url: https://www.pomerium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pomerium.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pomerium
- group: build
  title: ''
  type: Integrations
  url: https://www.pomerium.com/integrations
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/pomerium/mcp-servers
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pomerium/mcp-app-typescript-template
created: '2026-03-27'
description: Pomerium is an identity-aware reverse proxy that enables secure, zero-trust access to internal applications without a VPN.
finops:
- has_sources: false
  method: generated
  name: Pomerium Finops
  primary_unit: request
  service_category: API
  slug: pomerium-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pomerium.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Pomerium
nav: Providers
network: true
overview: 'Pomerium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Proxy and Zero Trust.


  Pomerium''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Pomerium Plans Pricing
  plan_count: 3
  slug: pomerium-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Pomerium Rate Limits
  slug: pomerium-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 10.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 46.7
    operational_transparency: 11.9
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pomerium/pomerium-2026-06-20T191915.png
security:
- kind: domain-security
  name: Pomerium Domain Security
  slug: pomerium-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pomerium
tags:
- Proxy
- Zero Trust
website: https://www.pomerium.com/
---
