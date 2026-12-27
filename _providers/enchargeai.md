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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/enchargeai/conformance/enchargeai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enchargeai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enchargeai/llms/enchargeai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enchargeai-llms.txt
- group: other
  href: https://artifacts.apis.io/enchargeai/hosts/enchargeai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enchargeai-hosts.yml
- group: other
  href: https://artifacts.apis.io/enchargeai/vendors/enchargeai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enchargeai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enchargeai.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.enchargeai.com/media
- group: company
  title: ''
  type: Blog
  url: https://www.enchargeai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EnChargeAI
- group: auth
  href: https://artifacts.apis.io/enchargeai/security/enchargeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enchargeai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enchargeai.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.enchargeai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: EnCharge AI develops advanced analog in‑memory computing GPUs and digital AI accelerators that deliver dramatically higher efficiency, compute density and lower total cost of ownership for AI workloads. Founded in 2022, the company offers both hardware and flexible software platforms to enable state‑of‑the‑art models at the edge and in the cloud, targeting enterprise and research customers. Their technology aims to break performance and sustainability limits of traditional AI chips.
image: https://cdn.prod.website-files.com/65402f08bc39306f5f20748d/656524b5e69b8c16df71dfb1_EnChargeAI.jpg
layout: provider
modified: '2026-12-01'
name: EnCharge AI
nav: Providers
network: true
overview: 'EnCharge AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Hardware, Analog Computing, Edge AI, and Semiconductors.


  EnCharge AI''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EnCharge AI Domain Security
  slug: enchargeai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: enchargeai
tags:
- Artificial Intelligence
- Hardware
- Analog Computing
- Edge AI
- Semiconductors
website: https://www.enchargeai.com
---
