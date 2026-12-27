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
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/freudly-ai/llms/freudly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freudly-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/freudly-ai/mcp/freudly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freudly-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freudly-ai/well-known/freudly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freudly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/freudly-ai/hosts/freudly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freudly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/freudly-ai/vendors/freudly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freudly-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freudly.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freudly.ai/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.freudly.ai/app/v2/login/
- group: company
  title: ''
  type: Blog
  url: https://freudly.ai/blog/
- group: auth
  href: https://artifacts.apis.io/freudly-ai/security/freudly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freudly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freudly.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://freudly.ai/mcp
  - status: 200
    url: https://freudly.ai/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: Freudly provides an online platform that offers more than 6,700 free psychological tests and quizzes covering personality, emotions, relationships, intelligence, career, and neurodiversity. Users can take tests anonymously, receive scores, norms, and plain-language explanations, and interact with an AI mental coach that suggests goals and small plans based on the results. The service includes mood journaling, a personal psychological portrait, and end‑to‑end encrypted chat for ongoing mental‑health support.
layout: provider
mcp_servers:
- description: Remote MCP server at freudly.ai.
  name: Freudly MCP Server
  slug: freudly-ai-mcp-yml
modified: '2026-11-08'
name: Freudly
nav: Providers
network: true
overview: 'Freudly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Psychological Tests, AI Mental Coach, Mental Health, Personality Assessment, and Mood Tracking.


  Freudly''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 65.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freudly-ai/freudly-ai-2026-12-08T210843.png
security:
- kind: domain-security
  name: Freudly Domain Security
  slug: freudly-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freudly-ai
tags:
- Psychological Tests
- AI Mental Coach
- Mental Health
- Personality Assessment
- Mood Tracking
- Neurodiversity
- Relationships
website: https://freudly.ai/
---
