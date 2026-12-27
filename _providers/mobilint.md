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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided at https://docs.mobilint.com but no machine‑readable OpenAPI/AsyncAPI/GraphQL contract was discovered.
  name: Mobilint API
  slug: mobilint-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mobilint/llms/mobilint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobilint-llms.txt
- group: other
  href: https://artifacts.apis.io/mobilint/hosts/mobilint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mobilint-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mobilint.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.mobilint.com/company/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mobilint
- group: company
  title: ''
  type: Blog
  url: https://www.mobilint.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mobilint.com/
- group: auth
  href: https://artifacts.apis.io/mobilint/security/mobilint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobilint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mobilint.com
coverage:
  checked: '2026-12-16'
  detail: Documentation at https://docs.mobilint.com provides no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.mobilint.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Mobilint designs and manufactures edge AI neural processing units (NPUs) for on-device and on-premises artificial intelligence workloads. Their hardware accelerators enable low-power, high-performance inference for applications such as computer vision, autonomous systems, and industrial IoT. Mobilint also provides a software SDK (qb) and tools for model conversion, allowing developers to deploy TensorFlow, ONNX, and PyTorch models onto their NPUs. The company offers evaluation kits, engineering support, and a partner ecosystem for integration and distribution.
image: https://framerusercontent.com/images/4wmfjs9OUa3XmSqYpXweuc1Bvk.jpg
layout: provider
modified: '2026-12-16'
name: Mobilint
nav: Providers
network: true
overview: 'Mobilint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Edge Computing, Neural Processing Units, and Hardware.


  Mobilint''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mobilint Domain Security
  slug: mobilint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mobilint
tags:
- Company
- Artificial Intelligence
- Edge Computing
- Neural Processing Units
- Hardware
website: https://www.mobilint.com
---
