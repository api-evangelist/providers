---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for provisioning GPU compute resources
  name: Massed Compute API
  slug: massed-compute-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.massedcompute.com/
- group: auth
  href: https://artifacts.apis.io/massedcompute-com/authentication/massedcompute-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/massedcompute-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/massedcompute-com/llms/massedcompute-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/massedcompute-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/massedcompute-com/well-known/massedcompute-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/massedcompute-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/massedcompute-com/hosts/massedcompute-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/massedcompute-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/massedcompute-com/vendors/massedcompute-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/massedcompute-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.massedcompute.com/
- group: auth
  title: ''
  type: Security
  url: https://massedcompute.com/category/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Massed-Compute/
- group: auth
  href: https://artifacts.apis.io/massedcompute-com/security/massedcompute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/massedcompute-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://massedcompute.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.massedcompute.com/api/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://vm.massedcompute.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://massedcompute.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://massedcompute.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://massedcompute.com/legal/privacy-policy/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/massed-compute/massed-compute-agent-plugin
coverage:
  checked: '2026-11-18'
  detail: OpenAPI spec endpoints return 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.massedcompute.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-18'
description: Massed Compute provides on-demand cloud GPU compute, offering flexible, high‑performance GPU clusters, bare‑metal servers, and API‑driven provisioning. Founded in 2021 as an NVIDIA Preferred Partner, it delivers transparent pricing, SOC 2, GDPR, and HIPAA‑compliant infrastructure for AI, machine learning, VFX rendering, and scientific simulations. The platform emphasizes no contracts, no hidden fees, and rapid provisioning for developers, startups, enterprises, and academic researchers.
image: https://i0.wp.com/massedcompute.com/wp-content/uploads/2026/05/m-mark-red-100.png?fit=100%2C100&ssl=1
layout: provider
modified: '2026-11-18'
name: Massed Compute
nav: Providers
network: true
overview: 'Massed Compute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, GPU, Compute, Artificial Intelligence, and HPC.


  Massed Compute''s developer surface includes documentation, authentication, API reference, pricing, engineering blog, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/massedcompute-com/massedcompute-com-2026-12-08T230306.png
security:
- kind: authentication
  name: Massed Compute Authentication
  slug: massedcompute-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Massed Compute Domain Security
  slug: massedcompute-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: massedcompute-com
tags:
- Cloud
- GPU
- Compute
- Artificial Intelligence
- HPC
- Company
website: https://massedcompute.com/
---
