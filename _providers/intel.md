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
    agentic_access: derived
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
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Intel Agentic Access
  operation_count: 5
  slug: intel-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.trustauthority.intel.com
  baseurl_source: declared
  description: Attestation verification operations
  name: intel Attestation API
  slug: intel-attestation-api
- baseURL: https://api.trustauthority.intel.com
  baseurl_source: declared
  description: Policy management operations
  name: intel Policies API
  slug: intel-policies-api
- baseURL: https://api.trustauthority.intel.com
  baseurl_source: declared
  description: Token management operations
  name: intel Tokens API
  slug: intel-tokens-api
- baseURL: https://api-portal.intel.com
  baseurl_source: contract
  description: Developer tools and toolkit operations
  name: intel Tools API
  slug: intel-tools-api
artifact_total: 16
collections:
- collection_type: open
  name: Intel one Attestation API
  slug: open-intel-attestation-api
- collection_type: open
  name: Intel oneAPI
  slug: open-intel-oneapi
- collection_type: open
  name: Intel one Attestation Policies API
  slug: open-intel-policies-api
- collection_type: open
  name: Intel one Attestation Tokens API
  slug: open-intel-tokens-api
- collection_type: open
  name: Intel one Attestation Tools API
  slug: open-intel-tools-api
- collection_type: open
  name: Intel Trust Authority API
  slug: open-intel-trust-authority-api
common:
- group: commercial
  href: https://artifacts.apis.io/intel/plans/intel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intel/rate-limits/intel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intel/finops/intel-finops.yml
  title: ''
  type: FinOps
  url: finops/intel-finops.yml
- group: company
  title: ''
  type: Website
  url: https://intel.com
- group: other
  href: https://artifacts.apis.io/intel/capabilities/intel-capability-edges.yml
  title: intel Business Capability Map
  type: CapabilityMap
  url: capabilities/intel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/intel/agentic-access/intel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/intel/security/intel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intel-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/intel-corporation
- group: company
  title: ''
  type: Blog
  url: https://newsroom.intel.com/feed
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/intel-performance-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/gpu-ai-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/dokimi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/neural-compressor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/auto-round
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/optimization-zone
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/aipc-devkit-install
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/intel-xpu-smartune
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/intel-ai-builder-superclaw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/intel/cpu-pinning-operator
description: Discover Intel® Trust Authority, the independent attestation service for securing your confidential computing workloads.
finops:
- has_sources: true
  method: generated
  name: Intel Finops
  primary_unit: not-applicable
  service_category: Confidential Computing + Developer Tools
  slug: intel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intel.png
layout: provider
modified: '2026-09-16'
name: Intel
nav: Providers
network: true
overview: 'Intel publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Attestation API, Policies API, Tokens API, and 1 more. Tagged areas include Fortune 100.


  The Intel catalog on APIs.io includes 1 Spectral governance ruleset.


  Intel''s developer surface includes engineering blog and 20 more developer resources.'
plans:
- name: Intel Plans Pricing
  plan_count: 3
  slug: intel-plans-pricing
press:
- date: ''
  title: Intel Corporation (INTC) Latest Press Releases & ...
  url: https://finance.yahoo.com/quote/INTC/press-releases/
- date: ''
  title: Intel Newsroom Home
  url: https://newsroom.intel.com/
- date: ''
  title: All News - Newsroom
  url: https://newsroom.intel.com/all-news
- date: ''
  title: 'Press Releases - Investor Relations :: Intel Corporation (INTC)'
  url: https://www.intc.com/news-events/press-releases?page=10
- date: ''
  title: NVIDIA and Intel to Develop AI Infrastructure and Personal ...
  url: http://nvidianews.nvidia.com/news/nvidia-and-intel-to-develop-ai-infrastructure-and-personal-computing-products
random_paper: 20
rate_limits:
- limit_count: 2
  name: Intel Rate Limits
  slug: intel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Intel API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: intel-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.88
  coverage:
    artifact_dirs: 19
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 17.9
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intel/intel-2026-06-20T183445.png
security:
- kind: domain-security
  name: Intel Domain Security
  slug: intel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intel
tags:
- Fortune 100
website: https://intel.com
---
