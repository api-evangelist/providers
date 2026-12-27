---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Linkup Agentic Access
  operation_count: 14
  slug: linkup-so-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 2
apis:
- baseURL: https://api.linkup.so/v1
  baseurl_source: declared
  description: The Credits API from Linkup — 1 operation(s) for credits.
  name: Linkup Credits API
  slug: linkup-so-credits-api
- baseURL: https://api.linkup.so/v1
  baseurl_source: declared
  description: The Fetch API from Linkup — 1 operation(s) for fetch.
  name: Linkup Fetch API
  slug: linkup-so-fetch-api
- baseURL: https://api.linkup.so/v1
  baseurl_source: declared
  description: The Research API from Linkup — 2 operation(s) for research.
  name: Linkup Research API
  slug: linkup-so-research-api
- baseURL: https://api.linkup.so/v1
  baseurl_source: declared
  description: The Search API from Linkup — 1 operation(s) for search.
  name: Linkup Search API
  slug: linkup-so-search-api
- baseURL: https://api.linkup.so
  baseurl_source: declared
  description: The Extract API from Linkup — 2 operation(s) for extract.
  name: Linkup Extract API
  slug: linkup-so-extract-api
- baseURL: https://api.linkup.so
  baseurl_source: declared
  description: The Responses API from Linkup — 1 operation(s) for responses.
  name: Linkup Responses API
  slug: linkup-so-responses-api
- baseURL: https://api.linkup.so
  baseurl_source: declared
  description: The Rewind API from Linkup — 2 operation(s) for rewind.
  name: Linkup Rewind API
  slug: linkup-so-rewind-api
- baseURL: https://api.linkup.so
  baseurl_source: declared
  description: The Tasks API from Linkup — 2 operation(s) for tasks.
  name: Linkup Tasks API
  slug: linkup-so-tasks-api
artifact_total: 21
collections:
- collection_type: open
  name: Linkup Credits API
  slug: open-linkup-so-credits-api
- collection_type: open
  name: Linkup Credits Fetch API
  slug: open-linkup-so-fetch-api
- collection_type: open
  name: Linkup Credits Research API
  slug: open-linkup-so-research-api
- collection_type: open
  name: Linkup Credits Search API
  slug: open-linkup-so-search-api
- collection_type: open
  name: Linkup API
  slug: open-linkup-so
common:
- group: other
  href: https://artifacts.apis.io/linkup-so/capabilities/linkup-so-capability-edges.yml
  title: Linkup Business Capability Map
  type: CapabilityMap
  url: capabilities/linkup-so-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linkup.so/pricing
- group: agent
  href: https://artifacts.apis.io/linkup-so/agentic-access/linkup-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkup-so-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/linkup-so/security/linkup-so-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linkup-so-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linkup-so/security/linkup-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkup-so-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/linkup-so/authentication/linkup-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkup-so-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LinkupPlatform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/linkup-platform
- group: company
  title: ''
  type: Website
  url: https://www.linkup.so
- group: docs
  title: ''
  type: Documentation
  url: https://docs.linkup.so
- group: commercial
  href: https://artifacts.apis.io/linkup-so/plans/linkup-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkup-so-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linkup-so/rate-limits/linkup-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkup-so-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.linkup.so/blog
- group: commercial
  href: https://artifacts.apis.io/linkup-so/finops/linkup-so-finops.yml
  title: ''
  type: FinOps
  url: finops/linkup-so-finops.yml
- group: other
  href: https://artifacts.apis.io/linkup-so/compliance/linkup-so-compliance.yml
  title: ''
  type: Attestations
  url: compliance/linkup-so-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linkupplatform/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linkupplatform/linkup-for-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linkupplatform/linkup-hermes-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linkupplatform/linkup-cursor-plugin
created: '2026-06-20'
description: Linkup is a production-grade web search and answer API for AI agents and LLMs. Its /search endpoint grounds model responses in real-time web context, returning ranked results, sourced answers with citations, or structured output, plus /fetch for clean LLM-ready markdown, an async /research endpoint, and a credits balance endpoint - all authenticated with a Bearer API key.
finops:
- has_sources: true
  method: generated
  name: Linkup Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: linkup-so-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/linkup-so.png
layout: provider
modified: '2026-06-20'
name: Linkup
nav: Providers
network: true
overview: 'Linkup publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Credits API, Fetch API, Research API, and 5 more. Tagged areas include Artificial Intelligence, LLM, Web Search, Grounding, and RAG.


  The Linkup catalog on APIs.io includes 1 Spectral governance ruleset.


  Linkup''s developer surface includes pricing, authentication, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Linkup Plans Pricing
  plan_count: 4
  slug: linkup-so-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Linkup Rate Limits
  slug: linkup-so-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Linkup API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 3
  slug: linkup-so-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.68
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 58.5
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linkup-so/linkup-so-2026-06-20T184547.png
security:
- kind: authentication
  name: Linkup Authentication
  slug: linkup-so-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Linkup Domain Security
  slug: linkup-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Linkup Trust Center
  slug: linkup-so-trust-center
  summary_line: SOC 2
slug: linkup-so
tags:
- Artificial Intelligence
- LLM
- Web Search
- Grounding
- RAG
website: https://www.linkup.so
---
