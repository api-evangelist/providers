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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for AgentMesh platform, covering Connect, Control, and Combine services.
  name: AgentMesh API
  slug: agentmesh-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/agentmesh-ai/cli/agentmesh-ai-cli.yml
  title: ''
  type: CLI
  url: cli/agentmesh-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/agentmesh-ai/authentication/agentmesh-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentmesh-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agentmesh-ai/llms/agentmesh-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentmesh-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentmesh-ai/well-known/agentmesh-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentmesh-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentmesh-ai/hosts/agentmesh-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentmesh-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentmesh.ai/terms.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agentmesh.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentmesh.ai/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.agentmesh.ai/getting-started.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.agentmesh.ai/
- group: auth
  href: https://artifacts.apis.io/agentmesh-ai/security/agentmesh-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentmesh-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentmesh.ai/
- group: commercial
  href: https://artifacts.apis.io/agentmesh-ai/terms/agentmesh-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentmesh-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentmesh-ai/privacy/agentmesh-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentmesh-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentmesh-ai/eligibility/agentmesh-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentmesh-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentmesh-ai/ai-preferences/agentmesh-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentmesh-ai-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: Developer docs are rendered with JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://dev.agentmesh.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AgentMesh is a network for every agent your company runs, buys or works with. It offers Connect to make each agent known, Control to keep it managed, and Combine to put agents to work together. The platform is built by AgentMesh, Inc., based in Denver, CO, aiming to simplify multi‑agent orchestration across enterprises.
image: https://agentmesh.ai/brand/png/og-image.png
layout: provider
modified: '2026-11-01'
name: AgentMesh
nav: Providers
network: true
overview: 'AgentMesh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Platform, and Orchestration.


  AgentMesh''s developer surface includes CLI, authentication, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentmesh-ai/agentmesh-ai-2026-12-08T091739.png
security:
- kind: authentication
  name: AgentMesh Authentication
  slug: agentmesh-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AgentMesh Domain Security
  slug: agentmesh-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentmesh-ai
tags:
- Company
- Artificial Intelligence
- Agents
- Platform
- Orchestration
website: https://agentmesh.ai/
---
