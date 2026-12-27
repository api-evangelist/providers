---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Dreamlit AI email automation platform
  name: Dreamlit AI API
  slug: dreamlit-ai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/dreamlit-ai/plans/dreamlit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dreamlit-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dreamlit-ai/conformance/dreamlit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dreamlit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dreamlit-ai/llms/dreamlit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreamlit-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/dreamlit-ai/mcp/dreamlit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dreamlit-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dreamlit-ai/well-known/dreamlit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dreamlit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/dreamlit-ai/hosts/dreamlit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreamlit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/dreamlit-ai/vendors/dreamlit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreamlit-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dreamlit.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreamlit.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://dreamlit.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.dreamlit.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://dreamlit.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://dreamlit.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://dreamlit.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://dreamlit.ai/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/dreamlit-ai/security/dreamlit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamlit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dreamlit.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dreamlit.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: null
    url: https://api.dreamlit.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Dreamlit AI provides AI‑driven lifecycle email automation, offering playbooks and expert‑run autopilot services to help businesses recover lost revenue through targeted activation, onboarding and win‑back email campaigns. Built by engineers from Google, Netflix, Stanford and Harmonic AI, the platform combines large‑language‑model agents with proven marketing strategies to run, test and optimise email flows at scale.
image: https://dreamlit.ai/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dreamlit.ai.
  name: Dreamlit AI MCP Server
  slug: dreamlit-ai-mcp-yml
modified: '2026-11-05'
name: Dreamlit AI
nav: Providers
network: true
overview: 'Dreamlit AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Email, Automation, and Lifecycle.


  Dreamlit AI''s developer surface includes pricing, documentation, changelog, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Dreamlit AI Plans Pricing
  plan_count: 3
  slug: dreamlit-ai-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 30.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dreamlit AI Domain Security
  slug: dreamlit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dreamlit-ai
tags:
- Company
- Artificial Intelligence
- Email
- Automation
- Lifecycle
- Marketing
website: https://dreamlit.ai/
---
