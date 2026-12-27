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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onereach.ai/terms/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.onereach.ai/
- group: agent
  href: https://artifacts.apis.io/onereach/llms/onereach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onereach-llms.txt
- group: agent
  href: https://artifacts.apis.io/onereach/well-known/onereach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onereach-well-known.yml
- group: other
  href: https://artifacts.apis.io/onereach/hosts/onereach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onereach-hosts.yml
- group: other
  href: https://artifacts.apis.io/onereach/vendors/onereach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onereach-vendors.yml
- group: build
  href: https://artifacts.apis.io/onereach/packages/onereach-packages.yml
  title: ''
  type: SDKs
  url: packages/onereach-packages.yml
- group: build
  href: https://artifacts.apis.io/onereach/packages/onereach-packages.yml
  title: ''
  type: Packages
  url: packages/onereach-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://onereach.ai/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://onereach.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OneReach
- group: auth
  href: https://artifacts.apis.io/onereach/security/onereach-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onereach-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onereach/security/onereach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onereach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onereach.ai
- group: docs
  title: ''
  type: Documentation
  url: https://onereach.ai/enterprise
- group: commercial
  title: ''
  type: Pricing
  url: https://onereach.ai/pricing
coverage:
  checked: '2026-12-17'
  detail: Access to OpenAPI spec at https://help.onereach.ai/openapi.json requires authentication (403)
  evidence:
  - status: 403
    url: https://help.onereach.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-17'
description: OneReach provides an enterprise‑grade AI Agent Management Platform (GSX) that enables organizations to build, orchestrate, and govern AI agents across multiple functions. The platform offers capabilities such as Communication Fabric, Contextual Memory, Cognitive Orchestration, Multi‑Agent Systems, and Human‑in‑the‑Loop supervision. It serves industries including banking, healthcare, telecommunications, and public sector, helping customers reduce risk, control costs, and ensure compliance through unified session management and policy enforcement. Founded in 2013, OneReach powers thousands of agents in production for large enterprises worldwide.
image: https://onereach.ai/wp-content/uploads/2026/10/cover.jpg?_t=1796140849
layout: provider
modified: '2026-12-17'
name: Onereach
nav: Providers
network: true
overview: 'Onereach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agent Management, Enterprise, and Platform.


  Onereach''s developer surface includes engineering blog, documentation, pricing, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 16.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onereach Domain Security
  slug: onereach-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Onereach Trust Center
  slug: onereach-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP, GDPR
slug: onereach
tags:
- Company
- Artificial Intelligence
- Agent Management
- Enterprise
- Platform
- Cloud
website: https://onereach.ai
---
