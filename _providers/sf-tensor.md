---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/sf-tensor/hosts/sf-tensor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sf-tensor-hosts.yml
- group: other
  href: https://artifacts.apis.io/sf-tensor/vendors/sf-tensor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sf-tensor-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sf-tensor
- group: auth
  href: https://artifacts.apis.io/sf-tensor/security/sf-tensor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sf-tensor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sf-tensor.com
- group: company
  title: ''
  type: Blog
  url: https://sf-tensor.com/news
- group: company
  title: ''
  type: Engineering Blog
  url: https://sf-tensor.com/engineering
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sf-tensor.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sf-tensor.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sf-tensor.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sf-tensor.com/legal/privacy
- group: company
  title: ''
  type: Careers
  url: https://sf-tensor.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sftensor
coverage:
  checked: '2026-12-23'
  detail: sf-tensor.com (homepage, sitemap, Model Foundry, Kernel Optimizer, Tensor Cloud launch post) publishes no developer docs, API reference or contract; contract probes of sf-tensor.com, api.sf-tensor.com, status and trust hosts found no OpenAPI/AsyncAPI/GraphQL/MCP, and the sf-tensor GitHub org's only repo (tcgen05) holds no contract.
  evidence:
  - status: 200
    url: https://sf-tensor.com
  - status: 200
    url: https://sf-tensor.com/sitemap.xml
  - status: 404
    url: https://sf-tensor.com/llms.txt
  - status: 200
    url: https://sf-tensor.com/model-foundry
  - status: 200
    url: https://sf-tensor.com/news/tensor-cloud-launch
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SF Tensor is a Y Combinator-backed AI training infrastructure company, founded in 2025, that provides one optimized, cross-vendor training stack for enterprise post-training and frontier pre-training. It handles everything between a model idea and the silicon (custom kernels, self-recovering frontier-scale infrastructure across NVIDIA, AMD, TPU and Trainium) so AI labs and enterprises can train models on proprietary data. Its public site does not document a developer API.
image: https://sf-tensor.com/images/introducing-sf-tensor.jpg
layout: provider
modified: '2026-12-23'
name: SF Tensor
nav: Providers
network: true
overview: 'SF Tensor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Model Training, and GPU Infrastructure.


  SF Tensor''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: SF Tensor Plans Pricing
  plan_count: 0
  slug: sf-tensor-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: SF Tensor Rate Limits
  slug: sf-tensor-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SF Tensor Domain Security
  slug: sf-tensor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sf-tensor
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Model Training
- GPU Infrastructure
- Y Combinator
website: https://sf-tensor.com
---
