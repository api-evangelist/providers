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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Thunder Compute Agentic Access
  operation_count: 16
  slug: thundercompute-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- description: The tnr command-line interface is the primary developer surface for Thunder Compute, wrapping the REST API to log in, create, connect to, snapshot, and delete GPU instances and transfer files. Authent
  name: Thunder Compute CLI (tnr)
  slug: thundercompute-cli
- baseURL: https://api.thundercompute.com:8443/v1
  baseurl_source: declared
  description: The Instances API from Thunder Compute — 6 operation(s) for instances.
  name: Thunder Compute Instances API
  slug: thundercompute-instances-api
- baseURL: https://api.thundercompute.com:8443/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from Thunder Compute — 1 operation(s) for pricing.
  name: Thunder Compute Pricing API
  slug: thundercompute-pricing-api
- baseURL: https://api.thundercompute.com:8443/v1
  baseurl_source: declared
  description: The Snapshots API from Thunder Compute — 3 operation(s) for snapshots.
  name: Thunder Compute Snapshots API
  slug: thundercompute-snapshots-api
- baseURL: https://api.thundercompute.com:8443/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Specs API from Thunder Compute — 1 operation(s) for specs.
  name: Thunder Compute Specs API
  slug: thundercompute-specs-api
- baseURL: https://api.thundercompute.com:8443/v1
  baseurl_source: declared
  description: The SSH Keys API from Thunder Compute — 3 operation(s) for ssh keys.
  name: Thunder Compute SSH Keys API
  slug: thundercompute-ssh-keys-api
- baseURL: https://api.thundercompute.com:8443/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Templates API from Thunder Compute — 1 operation(s) for templates.
  name: Thunder Compute Templates API
  slug: thundercompute-templates-api
- baseURL: https://api.thundercompute.com:8443/v1
  baseurl_source: declared
  description: The Tokens API from Thunder Compute — 1 operation(s) for tokens.
  name: Thunder Compute Tokens API
  slug: thundercompute-tokens-api
artifact_total: 24
collections:
- collection_type: open
  name: Thunder Compute Instances API
  slug: open-thundercompute-instances-api
- collection_type: open
  name: Thunder Compute Instances Pricing API
  slug: open-thundercompute-pricing-api
- collection_type: open
  name: Thunder Compute Instances Snapshots API
  slug: open-thundercompute-snapshots-api
- collection_type: open
  name: Thunder Compute Instances Specs API
  slug: open-thundercompute-specs-api
- collection_type: open
  name: Thunder Compute Instances SSH Keys API
  slug: open-thundercompute-ssh-keys-api
- collection_type: open
  name: Thunder Compute Instances Templates API
  slug: open-thundercompute-templates-api
- collection_type: open
  name: Thunder Compute Instances Tokens API
  slug: open-thundercompute-tokens-api
- collection_type: open
  name: Thunder Compute API
  slug: open-thundercompute
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thundercompute.com/pricing
- group: other
  href: https://artifacts.apis.io/thundercompute/capabilities/thundercompute-capability-edges.yml
  title: Thunder Compute Business Capability Map
  type: CapabilityMap
  url: capabilities/thundercompute-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thundercompute/agentic-access/thundercompute-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thundercompute-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thundercompute/security/thundercompute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thundercompute-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thundercompute/authentication/thundercompute-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thundercompute-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thunder-Compute
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thunder-compute
- group: company
  title: ''
  type: Website
  url: https://www.thundercompute.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.thundercompute.com/docs
- group: commercial
  href: https://artifacts.apis.io/thundercompute/plans/thundercompute-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thundercompute-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thundercompute/rate-limits/thundercompute-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thundercompute-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thundercompute/finops/thundercompute-finops.yml
  title: ''
  type: FinOps
  url: finops/thundercompute-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.thundercompute.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thunder-compute/thunder-openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thunder-compute/thunder-plugin
created: '2026-06-21'
description: Thunder Compute is a low-cost GPU cloud offering on-demand virtual GPU instances (T4, A6000, A100 80GB, L40, H100 PCIe) billed per minute. Developers provision and manage instances primarily through the tnr CLI, with a documented REST API at https://api.thundercompute.com:8443/v1 for creating, listing, modifying, and deleting instances, managing snapshots and SSH keys, and reading pricing/specs. A Terraform provider wraps the same API.
finops:
- has_sources: true
  method: generated
  name: Thunder Compute Finops
  primary_unit: ''
  service_category: Compute
  slug: thundercompute-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thundercompute.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.thundercompute.com over HTTP.
  name: Thunder Compute MCP Server
  slug: thundercompute
modified: '2026-06-21'
name: Thunder Compute
nav: Providers
network: true
overview: 'Thunder Compute publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Instances API, Pricing API, Snapshots API, and 5 more. Tagged areas include GPU, Cloud, Infrastructure, Artificial Intelligence, and Compute.


  The Thunder Compute catalog on APIs.io includes 1 Spectral governance ruleset.


  Thunder Compute''s developer surface includes pricing, authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Thunder Compute Plans Pricing
  plan_count: 16
  slug: thundercompute-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Thunder Compute Rate Limits
  slug: thundercompute-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Thunder Compute API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 1
  slug: thundercompute-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 48.3
    developer_ergonomics: 37.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thundercompute/thundercompute-2026-09-02T163644.png
security:
- kind: authentication
  name: Thunder Compute Authentication
  slug: thundercompute-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Thunder Compute Domain Security
  slug: thundercompute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thundercompute
tags:
- GPU
- Cloud
- Infrastructure
- Artificial Intelligence
- Compute
website: https://www.thundercompute.com
---
