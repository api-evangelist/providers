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
api_count: 1
apis:
- description: Developer documentation for Fetch.ai platform
  name: Fetch.ai API
  slug: fetchai-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/fetch-ai-research-and-development/conformance/fetch-ai-research-and-development-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetch-ai-research-and-development-conformance.yml
- group: other
  href: https://artifacts.apis.io/fetch-ai-research-and-development/hosts/fetch-ai-research-and-development-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fetch-ai-research-and-development-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetch-ai-research-and-development/vendors/fetch-ai-research-and-development-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fetch-ai-research-and-development-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fetch-ai-research-and-development/security/fetch-ai-research-and-development-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetch-ai-research-and-development-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.fetch.ai/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fetch.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fetch.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.fetch.ai/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fetch.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://www.fetch.ai/events
coverage:
  checked: '2026-11-30'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable API spec was found.
  evidence:
  - status: 200
    url: https://www.fetch.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Fetch.ai is a decentralized machine learning network that enables autonomous agents to discover, negotiate and transact with each other. The platform provides tools for building AI-driven applications, including a marketplace for data and services, a blockchain for secure coordination, and SDKs for developers. Fetch.ai aims to create a new economy of digital agents that can perform complex tasks across domains such as finance, supply chain, and IoT.
layout: provider
modified: '2026-11-29'
name: Fetch.ai
nav: Providers
network: true
overview: 'Fetch.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Decentralized, Machine Learning, Blockchain, and Autonomous Agents.


  Fetch.ai''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fetch.ai Domain Security
  slug: fetch-ai-research-and-development-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fetch-ai-research-and-development
tags:
- Artificial Intelligence
- Decentralized
- Machine Learning
- Blockchain
- Autonomous Agents
website: https://www.fetch.ai/docs
---
