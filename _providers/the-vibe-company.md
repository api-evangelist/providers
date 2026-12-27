---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
  score: 25.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Anonymous, read-only remote MCP server (Streamable HTTP) that lets agents list and search The Vibe Company public articles, read an article as Markdown in French or English, and retrieve the public Ca
  name: The Vibe Company Public Content MCP Server
  slug: public-content-mcp
- description: A2A 0.3.0 JSON-RPC agent that reads public The Vibe Company articles and returns the public booking link; no private data or writes, no authentication.
  name: The Vibe Company Public Content A2A Agent
  slug: public-content-a2a
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/the-vibe-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/the-vibe-company/conventions/the-vibe-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-vibe-company-conventions.yml
- group: auth
  href: https://artifacts.apis.io/the-vibe-company/authentication/the-vibe-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-vibe-company-authentication.yml
- group: design
  href: https://artifacts.apis.io/the-vibe-company/conformance/the-vibe-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-vibe-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-vibe-company/llms/the-vibe-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-vibe-company-llms.txt
- group: other
  href: https://artifacts.apis.io/the-vibe-company/a2a/the-vibe-company-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/the-vibe-company-a2a.yml
- group: agent
  href: https://artifacts.apis.io/the-vibe-company/mcp/the-vibe-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-vibe-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/the-vibe-company/well-known/the-vibe-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-vibe-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-vibe-company/hosts/the-vibe-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-vibe-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-vibe-company/vendors/the-vibe-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-vibe-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-vibe-company/security/the-vibe-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-vibe-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thevibecompany.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/The-Vibe-Company
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thevibecompany.co/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thevibecompany.co/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.thevibecompany.co/en/resources
- group: docs
  title: ''
  type: Documentation
  url: https://www.thevibecompany.co/auth.md
- group: operate
  title: ''
  type: Support
  url: https://www.thevibecompany.co/en/contact
created: '2026-12-24'
description: The Vibe Company (legal entity Quivr SAS) is a Paris AI-native agency founded in 2024 by Stan Girard and Antoine Dewez (Y Combinator W24) that builds AI products, deploys agentic automation inside companies and trains teams. It maintains open-source projects such as Quivr and MegaParse and exposes its public articles and booking link to agents through an anonymous, read-only MCP server, an A2A agent card, published Agent Skills and llms.txt.
image: https://www.thevibecompany.co/favicon-192.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.thevibecompany.co over streamable HTTP; 3 tools listed.
  name: The Vibe Company MCP Server
  slug: co-thevibecompany-public-content
modified: '2026-12-24'
name: The Vibe Company
nav: Providers
network: true
overview: 'The Vibe Company is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agency, AI Agents, MCP, and A2A.


  The Vibe Company''s developer surface includes authentication, engineering blog, documentation, support, and 14 more developer resources.'
plans:
- name: The Vibe Company Plans Pricing
  plan_count: 0
  slug: the-vibe-company-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: The Vibe Company Rate Limits
  slug: the-vibe-company-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 21.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: The Vibe Company Authentication
  slug: the-vibe-company-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: The Vibe Company Domain Security
  slug: the-vibe-company-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 2
skills:
- name: book-a-call-with-the-vibe-company
  slug: the-vibe-company-book-a-call-with-the-vibe-company
  url: https://artifacts.apis.io/the-vibe-company/skills/the-vibe-company-book-a-call-with-the-vibe-company.md
- name: read-tvc-articles
  slug: the-vibe-company-read-tvc-articles
  url: https://artifacts.apis.io/the-vibe-company/skills/the-vibe-company-read-tvc-articles.md
slug: the-vibe-company
tags:
- Company
- AI Agency
- AI Agents
- MCP
- A2A
- Agent Skills
- Consulting
- France
website: https://thevibecompany.co
---
