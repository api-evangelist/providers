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
  - '{''url'': ''https://www.packer.io/'', ''status'': 308, ''note'': ''declared website redirects to https://developer.hashicorp.com/packer — a different registrable domain (packer.io -> hashicorp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Packer Agentic Access
  operation_count: 24
  slug: packer-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 1
apis:
- description: Open-source tool for creating identical machine images for multiple platforms from a single source configuration.
  name: Packer
  slug: packer
- baseURL: https://api.cloud.hashicorp.com
  baseurl_source: declared
  description: The PackerService API from Packer — 13 operation(s) for packerservice.
  name: Packer PackerService API
  slug: packer-packerservice-api
artifact_total: 11
collections:
- collection_type: open
  name: HashiCorp Cloud Platform Packer Artifact Registry PackerService API
  slug: open-packer-packerservice-api
- collection_type: open
  name: HashiCorp Cloud Platform Packer Artifact Registry
  slug: open-packer
common:
- group: commercial
  href: https://artifacts.apis.io/packer/plans/packer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/packer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/packer/rate-limits/packer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/packer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/packer/finops/packer-finops.yml
  title: ''
  type: FinOps
  url: finops/packer-finops.yml
- group: other
  href: https://artifacts.apis.io/packer/capabilities/packer-capability-edges.yml
  title: Packer Business Capability Map
  type: CapabilityMap
  url: capabilities/packer-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/packer/agentic-access/packer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/packer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/packer/security/packer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/packer/authentication/packer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/packer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.packer.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hashicorp.com/packer/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashicorp/packer
- group: operate
  title: ''
  type: Community
  url: https://discuss.hashicorp.com/c/packer
created: '2026-03-16'
description: Packer is an open-source tool by HashiCorp for creating identical machine images for multiple platforms from a single source configuration. It automates the creation of pre-configured virtual machine and container images. HCP Packer adds a hosted artifact registry with a REST API for tracking image metadata, versions, channels, and security signals.
finops:
- has_sources: false
  method: generated
  name: Packer Finops
  primary_unit: request
  service_category: API
  slug: packer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/packer.png
layout: provider
modified: '2026-05-19'
name: Packer
nav: Providers
network: true
overview: 'Packer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including PackerService API, and 1 more. Tagged areas include Automation, DevOps, HashiCorp, Image Building, and Infrastructure as Code.


  The Packer catalog on APIs.io includes 1 Spectral governance ruleset.


  Packer''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Packer Plans Pricing
  plan_count: 3
  slug: packer-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Packer Rate Limits
  slug: packer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Packer API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: packer-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 29.5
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/packer/packer-2026-06-20T191313.png
security:
- kind: authentication
  name: Packer Authentication
  slug: packer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Packer Domain Security
  slug: packer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: packer
tags:
- Automation
- DevOps
- HashiCorp
- Image Building
- Infrastructure as Code
website: https://www.packer.io/
---
