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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Giskard AI platform providing endpoints for model evaluation, audits, and dataset management.
  name: Giskard API
  slug: giskard-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/giskard-ai/authentication/giskard-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/giskard-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/giskard-ai/llms/giskard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giskard-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/giskard-ai/well-known/giskard-ai-notion-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/giskard-ai-notion-security.txt
- group: agent
  href: https://artifacts.apis.io/giskard-ai/well-known/giskard-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/giskard-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/giskard-ai/hosts/giskard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giskard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/giskard-ai/vendors/giskard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giskard-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.giskard.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.giskard.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.giskard.ai/knowledge-categories/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Giskard-AI
- group: company
  title: ''
  type: Blog
  url: https://www.giskard.ai/knowledge-categories/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.giskard.ai/hub/sdk/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.giskard.ai/
- group: auth
  href: https://artifacts.apis.io/giskard-ai/security/giskard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giskard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.giskard.ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giskard-ai/giskard-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giskard-ai/giskard-oss
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giskard-ai/giskard-actions
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/giskard-ai/epure
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.giskard.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.giskard.ai/.well-known/agent-skills/index.json
created: '2026-12-02'
description: Giskard is an AI Red Teaming and LLM security platform that helps organizations test, evaluate, and guard their generative AI models. The company provides tools for continuous red‑teaming, model evaluation, and guardrails, with use‑cases across finance, healthcare, manufacturing, and more. It offers open‑source components, detailed documentation, and enterprise‑grade solutions for AI risk management.
image: https://cdn.prod.website-files.com/601d6f7d0b9c984f07bf10bc/68c2d6145cd458e5404dff1d_open-graph-image.jpg
layout: provider
modified: '2026-12-02'
name: Giskard
nav: Providers
network: true
overview: 'Giskard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Red Teaming, and LLM.


  Giskard''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 15.1
      score: 18.8
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/giskard-ai/giskard-ai-2026-12-08T212415.png
security:
- kind: authentication
  name: Giskard Authentication
  slug: giskard-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Giskard Domain Security
  slug: giskard-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: giskard-ai
tags:
- Company
- Artificial Intelligence
- Security
- Red Teaming
- LLM
website: https://www.giskard.ai
---
