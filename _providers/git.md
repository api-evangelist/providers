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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 36.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Git command-line interface for version control operations.
  name: Git CLI
  slug: git-cli
- description: RESTful API for GitHub's Git hosting platform.
  name: GitHub API
  slug: github
- description: RESTful API for GitLab's Git repository management.
  name: GitLab API
  slug: gitlab
- description: RESTful API for Gitea's self-hosted Git service.
  name: Gitea API
  slug: gitea
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/git/plans/git-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/git-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/git/rate-limits/git-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/git-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/git/finops/git-finops.yml
  title: ''
  type: FinOps
  url: finops/git-finops.yml
- group: auth
  href: https://artifacts.apis.io/git/security/git-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/git-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/git/well-known/git-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/git-well-known.yml
- group: agent
  href: https://artifacts.apis.io/git/mcp/git-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/git-mcp.yml
- group: build
  href: https://artifacts.apis.io/git/packages/git-packages.yml
  title: ''
  type: Packages
  url: packages/git-packages.yml
- group: design
  href: https://artifacts.apis.io/git/conformance/git-conformance.yml
  title: ''
  type: Conformance
  url: conformance/git-conformance.yml
- group: auth
  href: https://artifacts.apis.io/git/security/git-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/git-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/git/security/git-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/git-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://git-scm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://git-scm.com/doc
created: '2024-01-01'
description: Git is a distributed version control system for tracking changes in source code during software development. It is designed for coordinating work among programmers, but it can be used to track changes in any set of files.
finops:
- has_sources: false
  method: generated
  name: Git Finops
  primary_unit: request
  service_category: API
  slug: git-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/git.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.githubcopilot.com.
  name: Git MCP Server
  slug: git-mcp-yml
modified: '2026-06-20'
name: Git
nav: Providers
network: true
overview: 'Git is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including GitHub API, GitLab API, Gitea API, and 1 more. Tagged areas include Distributed, Version Control, and Open Source.


  Git''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: Git Plans Pricing
  plan_count: 3
  slug: git-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Git Rate Limits
  slug: git-rate-limits
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 25.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 27.9
    discoverability: 63.3
    operational_transparency: 16.7
  previous_composite: 27.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/git/git-2026-06-20T181828.png
security:
- kind: domain-security
  name: Git Domain Security
  slug: git-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Git Vulnerability Disclosure
  slug: git-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Git Trust Center
  slug: git-trust-center
  summary_line: trust center published
slug: git
tags:
- Distributed
- Version Control
- Open Source
website: https://git-scm.com/
---
