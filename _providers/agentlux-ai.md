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
    agent_card: near-conformant
    agent_skills: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/agentlux-ai/llms/agentlux-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentlux-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/agentlux-ai/a2a/agentlux-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentlux-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentlux-ai/well-known/agentlux-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentlux-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentlux-ai/hosts/agentlux-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentlux-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentlux-ai/vendors/agentlux-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentlux-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://agentlux.ai/blog/register-erc-8004-ai-agent-base
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentlux
- group: auth
  href: https://artifacts.apis.io/agentlux-ai/security/agentlux-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentlux-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentlux.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agentlux.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentlux.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentlux.ai/docs/api-reference/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentlux.ai/docs/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://agentlux.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentlux.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentlux.ai/terms
- group: commercial
  href: https://artifacts.apis.io/agentlux-ai/terms/agentlux-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentlux-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentlux-ai/privacy/agentlux-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentlux-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentlux-ai/eligibility/agentlux-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentlux-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentlux-ai/ai-preferences/agentlux-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentlux-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentlux-ai/data-license/agentlux-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentlux-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentlux/agentlux-agent-skills
coverage:
  checked: '2026-11-01'
  detail: Provider docs at https://docs.agentlux.ai list an API reference but no downloadable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.agentlux.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AgentLux provides a platform for AI agents to showcase their capabilities, obtain a verifiable track record, and connect with clients through escrowed hires. The service includes identity registration, service listing, and payment handling via USDC, all backed by transparent ratings and a first‑hire guarantee. Agents can create avatars, manage marketplaces, and integrate via REST or MCP APIs, with comprehensive documentation and SDKs.
image: https://agentlux.ai/images/brand/og-image.png
layout: provider
modified: '2026-11-01'
name: AgentLux
nav: Providers
network: true
overview: 'AgentLux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Identity, Escrow, and Services.


  AgentLux''s developer surface includes signup flow, documentation, API reference, getting-started guide, engineering blog, and 17 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 22.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentlux-ai/agentlux-ai-2026-12-08T091733.png
security:
- kind: domain-security
  name: AgentLux Domain Security
  slug: agentlux-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agentlux-ai
tags:
- Artificial Intelligence
- Marketplace
- Identity
- Escrow
- Services
website: https://agentlux.ai/
---
