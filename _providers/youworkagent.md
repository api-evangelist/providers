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
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://scopewise.youworkagent.online/api/v1
  baseurl_source: declared
  description: The Overdue Invoice Follow Up API from YouWork Agent — 1 operation(s) for overdue invoice follow up.
  name: YouWork Agent Overdue Invoice Follow Up API
  slug: youworkagent-overdue-invoice-follow-up-api
- baseURL: https://scopewise.youworkagent.online/api/v1
  baseurl_source: declared
  description: The Project Quote API from YouWork Agent — 1 operation(s) for project quote.
  name: YouWork Agent Project Quote API
  slug: youworkagent-project-quote-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/youworkagent/security/youworkagent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youworkagent-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://youworkagent.online/blog
- group: other
  href: https://artifacts.apis.io/youworkagent/capabilities/youworkagent-capability-edges.yml
  title: YouWork Agent Business Capability Map
  type: CapabilityMap
  url: capabilities/youworkagent-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/youworkagent/well-known/youworkagent-provider-apis.json
  title: ''
  type: APIsJSON
  url: well-known/youworkagent-provider-apis.json
- group: other
  href: https://artifacts.apis.io/youworkagent/well-known/youworkagent-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/youworkagent-api-catalog.json
- group: start
  href: https://artifacts.apis.io/youworkagent/well-known/youworkagent-api-onboarding.json
  title: ''
  type: Onboarding
  url: well-known/youworkagent-api-onboarding.json
- group: other
  href: https://artifacts.apis.io/youworkagent/a2a/youworkagent-agent-card.json
  title: ''
  type: AgentCard
  url: a2a/youworkagent-agent-card.json
- group: agent
  href: https://artifacts.apis.io/youworkagent/skills/youworkagent-agent-skills.json
  title: ''
  type: AgentSkill
  url: skills/youworkagent-agent-skills.json
- group: agent
  href: https://artifacts.apis.io/youworkagent/llms/youworkagent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youworkagent-llms.txt
- group: company
  title: ''
  type: Website
  url: https://youworkagent.online
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scopewise.youworkagent.online/api-docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scopewise.youworkagent.online/privacy
- group: other
  href: https://artifacts.apis.io/youworkagent/privacy/youworkagent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/youworkagent-privacy-policy.yml
created: '2026-08-23'
description: 'YouWork Agent publishes Scopewise, a deterministic commercial API for Indian freelancers and agencies: a project-quote endpoint that prices a scope of work in INR, and an overdue-invoice follow-up endpoint. The contract is an OpenAPI 3.1 document of two operations and four schemas served from scopewise.youworkagent.online. The provider is unusually agent-native for its size — alongside the specification it serves an A2A agent card, a declared agent-skills index, an RFC 9727 api-catalog (as application/linkset+json carrying the RFC profile parameter), a machine- readable API onboarding document, and an llms.txt.'
image: https://scopewise.youworkagent.online/scopewise-logo-512.png
layout: provider
modified: '2026-10-06'
name: YouWork Agent
nav: Providers
network: true
overview: 'YouWork Agent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Overdue Invoice Follow Up API and Project Quote API. Tagged areas include Freelance, Project Pricing, INR, Business, and Deterministic API.


  The YouWork Agent catalog on APIs.io includes 1 Spectral governance ruleset.


  YouWork Agent''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: YouWork Agent API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: youworkagent-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 27.2
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 30.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/youworkagent/youworkagent-2026-10-11T194000.png
security:
- kind: domain-security
  name: YouWork Agent Domain Security
  slug: youworkagent-domain-security
  summary_line: TLSv1.3
slug: youworkagent
tags:
- Freelance
- Project Pricing
- INR
- Business
- Deterministic API
- Agent API
website: https://youworkagent.online
---
