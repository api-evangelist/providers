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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Generic command-line registry client used to push and pull OCI artifacts to and from any OCI-compliant container registry.
  name: ORAS CLI
  slug: cli
- description: Client libraries for building custom OCI artifact tools and integrations on top of ORAS, available across multiple language ecosystems including Go, Rust, Python, JavaScript, .NET, and Java.
  name: ORAS Client Libraries
  slug: client-libraries
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/oras/plans/oras-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oras-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oras/rate-limits/oras-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oras-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oras/finops/oras-finops.yml
  title: ''
  type: FinOps
  url: finops/oras-finops.yml
- group: auth
  href: https://artifacts.apis.io/oras/security/oras-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oras-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oras.land/
- group: docs
  title: ''
  type: Documentation
  url: https://oras.land/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oras-project
- group: operate
  title: ''
  type: Community
  url: https://oras.land/community/
- group: other
  title: ''
  type: CNCF
  url: https://www.cncf.io/projects/oras/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/oras-project/oras-mcp
- group: company
  title: ''
  type: Blog
  url: https://oras.land/blog/atom.xml
created: '2026-03-16'
description: ORAS (OCI Registry As Storage) is a CNCF project that provides a CLI and a set of client libraries for pushing and pulling arbitrary OCI artifacts to and from OCI-compliant registries, allowing container registries to be used as a generic artifact distribution mechanism.
finops:
- has_sources: false
  method: generated
  name: ORAS Finops
  primary_unit: request
  service_category: API
  slug: oras-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oras.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: ORAS
nav: Providers
network: true
overview: 'ORAS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artifact Storage, Cloud-Native, Container Registry, and OCI.


  ORAS''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: ORAS Plans Pricing
  plan_count: 3
  slug: oras-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: ORAS Rate Limits
  slug: oras-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.3
    operational_transparency: 11.9
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oras/oras-2026-06-20T191150.png
security:
- kind: domain-security
  name: ORAS Domain Security
  slug: oras-domain-security
  summary_line: TLSv1.3 · HSTS
slug: oras
tags:
- Artifact Storage
- Cloud-Native
- Container Registry
- OCI
website: https://oras.land/
---
