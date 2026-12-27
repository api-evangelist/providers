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
  band: agent-ready
  dimensions:
    agent_card: conformant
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The provider offers an MCP educational platform but does not expose a public developer API.
  name: DesarrolloMCP API
  slug: desarrollomcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/desarrollomcp-com/llms/desarrollomcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/desarrollomcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/desarrollomcp-com/a2a/desarrollomcp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/desarrollomcp-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/desarrollomcp-com/well-known/desarrollomcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/desarrollomcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/desarrollomcp-com/hosts/desarrollomcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/desarrollomcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/desarrollomcp-com/vendors/desarrollomcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/desarrollomcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://desarrollomcp.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://desarrollomcp.com/register?redirect=%2Faprende%2F01-introduccion
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://desarrollomcp.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://desarrollomcp.com/blog
- group: auth
  href: https://artifacts.apis.io/desarrollomcp-com/security/desarrollomcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desarrollomcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://desarrollomcp.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://desarrollomcp.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-05'
  detail: DesarrolloMCP provides an educational MCP platform but no public developer API or documentation.
  evidence:
  - status: 200
    url: https://desarrollomcp.com/
  reason: no-developer-program
  state: none
created: '2026-11-05'
description: DesarrolloMCP offers a Spanish-language course on Model‑Centered Programming (MCP), teaching developers how to design servers that effectively leverage AI models. The curriculum includes 32 lessons covering the 2026‑07‑28 specification, with free basic content and paid advanced (10 €) and expert (25 €) tracks. It aims to empower creators to decide what to build and how to structure code for optimal model usage.
image: https://desarrollomcp.com/opengraph.jpg
layout: provider
modified: '2026-11-05'
name: DesarrolloMCP
nav: Providers
network: true
overview: 'DesarrolloMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Programming, Spanish, and MCP.


  DesarrolloMCP''s developer surface includes signup flow, engineering blog, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DesarrolloMCP Domain Security
  slug: desarrollomcp-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: desarrollomcp-com
tags:
- Education
- Artificial Intelligence
- Programming
- Spanish
- MCP
website: https://desarrollomcp.com/
---
