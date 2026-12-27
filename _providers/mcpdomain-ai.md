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
    agent_card: near-conformant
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCPDomain provides domain registration and management via MCP protocol.
  name: MCPDomain API
  slug: mcpdomain-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mcpdomain-ai/llms/mcpdomain-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpdomain-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpdomain-ai/a2a/mcpdomain-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mcpdomain-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/mcpdomain-ai/hosts/mcpdomain-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpdomain-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpdomain-ai/vendors/mcpdomain-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpdomain-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mcpdomain-ai/security/mcpdomain-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpdomain-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpdomain.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://mcpdomain.ai/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpdomain.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpdomain.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/danboabes/mcpdomain
created: '2026-11-18'
description: MCPDomain is a domain registrar built specifically for AI agents, enabling large language models like Claude, ChatGPT, and Gemini to check domain availability, register domains, configure email forwarding, and manage DNS directly within conversations. The service offers free tools without authentication and premium features requiring a free account, aiming to eliminate the need for human users to switch tabs or visit traditional registrar websites. It integrates with various AI client tools and provides AI bot intelligence on domain visits.
layout: provider
modified: '2026-11-18'
name: MCPDomain
nav: Providers
network: true
overview: 'MCPDomain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Registrar, AI Agents, Email Forwarding, Domain Transfer, and OpenSRS.


  MCPDomain''s developer surface includes API reference and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 5.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpdomain-ai/mcpdomain-ai-2026-12-08T230435.png
security:
- kind: domain-security
  name: MCPDomain Domain Security
  slug: mcpdomain-ai-domain-security
  summary_line: TLSv1.3
slug: mcpdomain-ai
tags:
- Domain Registrar
- AI Agents
- Email Forwarding
- Domain Transfer
- OpenSRS
website: https://mcpdomain.ai/
---
