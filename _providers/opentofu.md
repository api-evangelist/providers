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
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 11.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenTofu is a CLI-driven infrastructure-as-code tool forked from Terraform. The opentofu binary reads HashiCorp Configuration Language (HCL) configuration, plans changes, and applies them against clou
  name: OpenTofu CLI
  slug: opentofu-cli
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/opentofu/plans/opentofu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentofu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opentofu/rate-limits/opentofu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentofu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentofu/finops/opentofu-finops.yml
  title: ''
  type: FinOps
  url: finops/opentofu-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/opentofu/opentofu/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/opentofu/opentofu/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/opentofu/opentofu/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/opentofu/opentofu/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/opentofu/opentofu/blob/main/CONTRIBUTING.md
- group: commercial
  title: MPL-2.0
  type: License
  url: https://github.com/opentofu/opentofu/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/opentofu/security/opentofu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentofu-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opentofuorg
- group: company
  title: OpenTofu
  type: Website
  url: https://opentofu.org/
- group: docs
  title: Documentation
  type: Documentation
  url: https://opentofu.org/docs/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://opentofu.org/docs/intro/install/
- group: build
  title: GitHub Repository
  type: GitHubRepository
  url: https://github.com/opentofu/opentofu
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/opentofu
- group: company
  title: Blog
  type: Blog
  url: https://opentofu.org/blog/
- group: operate
  title: Community
  type: Community
  url: https://opentofu.org/community/
- group: operate
  title: Change Log
  type: ChangeLog
  url: https://github.com/opentofu/opentofu/blob/main/CHANGELOG.md
- group: auth
  title: Security
  type: Security
  url: https://github.com/opentofu/opentofu/security/policy
- group: other
  title: Downloads
  type: Downloads
  url: https://opentofu.org/docs/intro/install/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/opentofu/opentofu-mcp-server
- group: commercial
  href: https://artifacts.apis.io/opentofu/data-license/opentofu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opentofu-data-license.yml
created: '2025-01-01'
description: Open-source infrastructure as code tool forked from Terraform, providing a community-driven alternative for provisioning and managing cloud infrastructure using declarative configuration files.
finops:
- has_sources: false
  method: generated
  name: OpenTofu Finops
  primary_unit: request
  service_category: API
  slug: opentofu-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opentofu.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.opentofu.org over HTTP; 7 tools listed.
  name: OpenTofu MCP Server
  slug: opentofu
modified: '2026-05-19'
name: OpenTofu
nav: Providers
network: true
overview: 'OpenTofu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, DevOps, Infrastructure as Code, and Open Source.


  OpenTofu''s developer surface includes documentation, getting-started guide, engineering blog, changelog, and 19 more developer resources.'
plans:
- name: OpenTofu Plans Pricing
  plan_count: 3
  slug: opentofu-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: OpenTofu Rate Limits
  slug: opentofu-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: base
      contribution: 8.23
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 17.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 43.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 24.5
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/opentofu/opentofu-2026-06-20T191043.png
security:
- kind: domain-security
  name: OpenTofu Domain Security
  slug: opentofu-domain-security
  summary_line: TLSv1.3
slug: opentofu
tags:
- Cloud
- DevOps
- Infrastructure as Code
- Open Source
website: https://opentofu.org/
---
