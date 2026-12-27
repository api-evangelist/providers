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
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Read-only Agent2Agent JSON-RPC endpoint (message/send) answering questions about interior design, construction, renovation, cost bands, service areas and portfolio in Delhi NCR. Skills are discovered '
  name: Evas Designs Studio Agent (A2A)
  slug: evas-designs-studio-agent
- description: Remote Model Context Protocol server (Streamable HTTP, no authentication) exposing the studio agent as tools for asking questions, listing services, estimating construction cost, checking service area
  name: Evas Designs Studio MCP Server
  slug: evas-designs-mcp
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/evasdesigns-in/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evasdesigns-in/conventions/evasdesigns-in-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evasdesigns-in-conventions.yml
- group: auth
  href: https://artifacts.apis.io/evasdesigns-in/authentication/evasdesigns-in-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evasdesigns-in-authentication.yml
- group: agent
  href: https://artifacts.apis.io/evasdesigns-in/llms/evasdesigns-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evasdesigns-in-llms.txt
- group: other
  href: https://artifacts.apis.io/evasdesigns-in/a2a/evasdesigns-in-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/evasdesigns-in-a2a.yml
- group: agent
  href: https://artifacts.apis.io/evasdesigns-in/mcp/evasdesigns-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evasdesigns-in-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evasdesigns-in/well-known/evasdesigns-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evasdesigns-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/evasdesigns-in/hosts/evasdesigns-in-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/evasdesigns-in-hosts.yml
- group: auth
  href: https://artifacts.apis.io/evasdesigns-in/security/evasdesigns-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evasdesigns-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evasdesigns.in/
- group: docs
  title: ''
  type: Documentation
  url: https://evasdesigns.in/agent-access/
- group: company
  title: ''
  type: Blog
  url: https://evasdesigns.in/blog/
- group: operate
  title: ''
  type: Support
  url: https://evasdesigns.in/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evasdesigns.in/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evasdesigns.in/terms-and-conditions
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://evasdesigns.in/privacy-policy
created: '2026-12-23'
description: 'Evas Designs is a luxury design-build studio in Gurugram and South Delhi, India, delivering architecture, interior design, house construction and home renovation across Delhi NCR under a single contract. It publishes an agent surface for its knowledge base: the Evas Designs Studio Agent, a read-only A2A (Agent2Agent) JSON-RPC endpoint with an agent card, a remote MCP server over Streamable HTTP, Agent Skill documents, llms.txt files and a machine-readable manifest, all without authentication.'
image: https://evasdesigns.in/images/og-cover.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at evasdesigns.in over streamable HTTP; 5 tools listed.
  name: Evas Designs Studio MCP Server
  slug: evas-designs-mcp
modified: '2026-12-23'
name: Evas Designs
nav: Providers
network: true
overview: 'Evas Designs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Interior Design, Architecture, Construction, and Home Renovation.


  Evas Designs'' developer surface includes authentication, documentation, engineering blog, support, and 12 more developer resources.'
plans:
- name: Evas Designs Plans Pricing
  plan_count: 0
  slug: evasdesigns-in-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Evas Designs Rate Limits
  slug: evasdesigns-in-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 18.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Evas Designs Authentication
  slug: evasdesigns-in-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Evas Designs Domain Security
  slug: evasdesigns-in-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: evas-construction
  slug: evasdesigns-in-evas-construction
  url: https://artifacts.apis.io/evasdesigns-in/skills/evasdesigns-in-evas-construction.md
- name: evas-designs-studio
  slug: evasdesigns-in-evas-designs-studio
  url: https://artifacts.apis.io/evasdesigns-in/skills/evasdesigns-in-evas-designs-studio.md
- name: evas-interior-design
  slug: evasdesigns-in-evas-interior-design
  url: https://artifacts.apis.io/evasdesigns-in/skills/evasdesigns-in-evas-interior-design.md
- name: evas-project-costs
  slug: evasdesigns-in-evas-project-costs
  url: https://artifacts.apis.io/evasdesigns-in/skills/evasdesigns-in-evas-project-costs.md
- name: evas-renovation
  slug: evasdesigns-in-evas-renovation
  url: https://artifacts.apis.io/evasdesigns-in/skills/evasdesigns-in-evas-renovation.md
slug: evasdesigns-in
tags:
- Company
- Interior Design
- Architecture
- Construction
- Home Renovation
- A2A
- MCP
- AI Agents
- India
website: https://evasdesigns.in/
---
