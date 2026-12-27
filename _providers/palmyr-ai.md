---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 8
  name: Palmyr Agentic Access
  operation_count: 53
  slug: palmyr-ai-agentic-access
  summary_line: 53 operations · 37 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The cards API from Palmyr — 2 operation(s) for cards.
  name: Palmyr Cards API
  slug: palmyr-ai-cards-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The communications API from Palmyr — 14 operation(s) for communications.
  name: Palmyr Communications API
  slug: palmyr-ai-communications-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The Compute API from Palmyr — 5 operation(s) for compute.
  name: Palmyr Compute API
  slug: palmyr-ai-compute-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The Domains API from Palmyr — 4 operation(s) for domains.
  name: Palmyr Domains API
  slug: palmyr-ai-domains-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The Email API from Palmyr — 1 operation(s) for email.
  name: Palmyr Email API
  slug: palmyr-ai-email-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The free API from Palmyr — 5 operation(s) for free.
  name: Palmyr Free API
  slug: palmyr-ai-free-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The orchestration API from Palmyr — 1 operation(s) for orchestration.
  name: Palmyr Orchestration API
  slug: palmyr-ai-orchestration-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The Phone API from Palmyr — 1 operation(s) for phone.
  name: Palmyr Phone API
  slug: palmyr-ai-phone-api
- baseURL: https://palmyr.ai
  baseurl_source: declared
  description: The Social API from Palmyr — 15 operation(s) for social.
  name: Palmyr Social API
  slug: palmyr-ai-social-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/palmyr-ai/capabilities/palmyr-ai-capability-edges.yml
  title: Palmyr Business Capability Map
  type: CapabilityMap
  url: capabilities/palmyr-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/palmyr-ai/agentic-access/palmyr-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/palmyr-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/palmyr-ai/plans/palmyr-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/palmyr-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/palmyr-ai/rules/palmyr-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/palmyr-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/palmyr-ai/vocabulary/palmyr-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/palmyr-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/palmyr-ai/cli/palmyr-ai-cli.yml
  title: ''
  type: CLI
  url: cli/palmyr-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/palmyr-ai/errors/palmyr-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/palmyr-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/palmyr-ai/conformance/palmyr-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/palmyr-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/palmyr-ai/llms/palmyr-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palmyr-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/palmyr-ai/a2a/palmyr-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/palmyr-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/palmyr-ai/hosts/palmyr-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/palmyr-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/palmyr-ai/vendors/palmyr-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/palmyr-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/palmyr-ai/authentication/palmyr-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/palmyr-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/palmyr-ai/security/palmyr-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palmyr-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://palmyr.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.palmyr.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.palmyr.ai/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.palmyr.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.palmyr.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.palmyr.ai/security/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0xArtex/Palmyr
created: '2026-11-20'
description: Palmyr provides infrastructure for autonomous AI agents, offering real‑world access to services such as phone calls, email, domain registration, and social media posting on platforms like X and TikTok. All interactions are paid per call in USDC via the x402 protocol, eliminating the need for API keys or traditional sign‑ups. The platform supplies a CLI, a comprehensive REST API, and a skill.md file that agents can read to understand available capabilities, enabling seamless integration of AI agents with external services.
layout: provider
modified: '2026-11-20'
name: Palmyr
nav: Providers
network: true
overview: 'Palmyr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Cards API, Communications API, Compute API, and 6 more. Tagged areas include Artificial Intelligence, Infrastructure, Autonomous Agents, Payments, and USDC.


  The Palmyr catalog on APIs.io includes 1 Spectral governance ruleset.


  Palmyr''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: Palmyr Plans Pricing
  plan_count: 5
  slug: palmyr-ai-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Palmyr API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: palmyr-ai-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 19.5
      score: 13.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.64
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 50.8
    developer_ergonomics: 48.8
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Palmyr Authentication
  slug: palmyr-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Palmyr Domain Security
  slug: palmyr-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: palmyr-ai
tags:
- Artificial Intelligence
- Infrastructure
- Autonomous Agents
- Payments
- USDC
website: https://palmyr.ai/
---
