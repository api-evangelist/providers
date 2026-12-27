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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Prisma Cloud Agentic Access
  operation_count: 2
  slug: prisma-cloud-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Prisma Cloud by Palo Alto Networks provides comprehensive cloud native security across the full application lifecycle, including vulnerability management, compliance, runtime protection, and cloud sec
  name: Prisma Cloud
  slug: prisma-cloud
- baseURL_template: https://{stack}.prismacloud.io
  baseurl_source: spec_template
  description: Login and JWT token lifecycle for Prisma Cloud CSPM.
  name: Prisma Cloud Authentication API
  slug: prisma-cloud-authentication-api
artifact_total: 12
collections:
- collection_type: open
  name: Prisma Cloud CSPM API () Authentication API
  slug: open-prisma-cloud-authentication-api
- collection_type: open
  name: Prisma Cloud CSPM API (Authentication)
  slug: open-prisma-cloud
common:
- group: commercial
  href: https://artifacts.apis.io/prisma-cloud/plans/prisma-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prisma-cloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prisma-cloud/rate-limits/prisma-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prisma-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prisma-cloud/finops/prisma-cloud-finops.yml
  title: ''
  type: FinOps
  url: finops/prisma-cloud-finops.yml
- group: agent
  href: https://artifacts.apis.io/prisma-cloud/agentic-access/prisma-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prisma-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prisma-cloud/security/prisma-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prisma-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prisma-cloud/authentication/prisma-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prisma-cloud-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/prisma-cloud-by-palo-alto-networks
- group: company
  title: ''
  type: Website
  url: https://www.paloaltonetworks.com/prisma/cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prismacloud.io/en
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prismacloud.io/en/enterprise-edition/content-collections/get-started/access-prisma-cloud
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PaloAltoNetworks
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paloaltonetworks.com/resources/guides/prisma-cloud-pricing-and-editions
- group: company
  title: ''
  type: Blog
  url: https://www.paloaltonetworks.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://sase.status.paloaltonetworks.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.paloaltonetworks.com/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/PaloAltoNetworks/prisma-airs-mcp
created: '2026-03-26'
description: Prisma Cloud by Palo Alto Networks is a comprehensive cloud-native security platform that provides full lifecycle protection for applications across multi-cloud and hybrid environments. It covers cloud security posture management, workload protection, identity security, and code security.
finops:
- has_sources: false
  method: generated
  name: Prisma Cloud Finops
  primary_unit: request
  service_category: API
  slug: prisma-cloud-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prisma-cloud.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Prisma Cloud
nav: Providers
network: true
overview: 'Prisma Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Authentication API, and 1 more. Tagged areas include Cloud-Native, Cloud Security, Compliance, Containers, and CSPM.


  The Prisma Cloud catalog on APIs.io includes 1 Spectral governance ruleset.


  Prisma Cloud''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Prisma Cloud Plans Pricing
  plan_count: 3
  slug: prisma-cloud-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Prisma Cloud Rate Limits
  slug: prisma-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Prisma Cloud API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: prisma-cloud-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 34.9
    discoverability: 63.3
    operational_transparency: 11.9
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prisma-cloud/prisma-cloud-2026-06-20T192110.png
security:
- kind: authentication
  name: Prisma Cloud Authentication
  slug: prisma-cloud-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Prisma Cloud Domain Security
  slug: prisma-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prisma-cloud
tags:
- Cloud-Native
- Cloud Security
- Compliance
- Containers
- CSPM
- Security
website: https://www.paloaltonetworks.com/prisma/cloud
---
