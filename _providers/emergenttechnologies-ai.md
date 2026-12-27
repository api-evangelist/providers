---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public, read-only remote MCP server (Streamable HTTP, no sign-in) that answers questions about Emergent Consulting and Emergent Data Licensing from Emergent's published fact book, estimates a data lic
  name: Emergent MCP Server
  slug: emergent-mcp-server
- description: Agent2Agent (A2A 1.0, JSON-RPC 2.0) endpoint for Emergent's own AI agent, which answers text messages from the published fact book with the facts it cites and can run its skills directly; it discloses
  name: Emergent A2A Agent
  slug: emergent-a2a-agent
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/emergenttechnologies-ai/rate-limits/emergenttechnologies-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emergenttechnologies-ai-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/emergenttechnologies-ai/changelog/emergenttechnologies-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emergenttechnologies-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/emergenttechnologies-ai/conventions/emergenttechnologies-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emergenttechnologies-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/emergenttechnologies-ai/authentication/emergenttechnologies-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emergenttechnologies-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/emergenttechnologies-ai/llms/emergenttechnologies-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emergenttechnologies-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/emergenttechnologies-ai/a2a/emergenttechnologies-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/emergenttechnologies-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/emergenttechnologies-ai/well-known/emergenttechnologies-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emergenttechnologies-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/emergenttechnologies-ai/hosts/emergenttechnologies-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/emergenttechnologies-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/emergenttechnologies-ai/integrations/emergenttechnologies-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/emergenttechnologies-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/emergenttechnologies-ai/vendors/emergenttechnologies-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/emergenttechnologies-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emergenttechnologies-ai/security/emergenttechnologies-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emergenttechnologies-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emergenttechnologies.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://emergenttechnologies.ai/agents
- group: operate
  title: ''
  type: ChangeLog
  url: https://emergenttechnologies.ai/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emergenttechnologies.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emergenttechnologies.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://emergenttechnologies.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Free-LLC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emergenttechnologies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://emergenttechnologies.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://emergenttechnologies.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://emergenttechnologies.ai/agents
created: '2026-12-23'
description: Emergent Technologies, Inc. (emergenttechnologies.ai) is an applied AI lab working on a trust framework for the internet of agents. It runs Emergent Data Licensing, which represents companies licensing their institutional knowledge and business records to AI labs, and Emergent Consulting, its AI and automation consulting practice, including enterprise private models trained on a company's own data. It publishes a public, read-only MCP server and an A2A 1.0 agent that answer from its published fact book with sources. Not affiliated with Emergent (emergent.sh) or Emergent Technologies of Austin, Texas (emergenttechnologies.com).
image: https://emergenttechnologies.ai/brand/emergent-mark-silver-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at emergenttechnologies.ai over streamable HTTP; 8 tools listed.
  name: Emergent Technologies MCP Server
  slug: ai-emergenttechnologies-emergent
modified: '2026-12-23'
name: Emergent Technologies
nav: Providers
network: true
overview: 'Emergent Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Licensing, Consulting, and MCP.


  Emergent Technologies'' developer surface includes changelog, authentication, documentation, support, and 18 more developer resources.'
plans:
- name: Emergent Technologies Plans Pricing
  plan_count: 0
  slug: emergenttechnologies-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Emergent Technologies Rate Limits
  slug: emergenttechnologies-ai-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Emergent Technologies Authentication
  slug: emergenttechnologies-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Emergent Technologies Domain Security
  slug: emergenttechnologies-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emergenttechnologies-ai
tags:
- Company
- Artificial Intelligence
- Data Licensing
- Consulting
- MCP
- A2A
- Agent-Native
website: https://emergenttechnologies.ai/
---
