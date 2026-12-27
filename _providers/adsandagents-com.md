---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Ads & Agents Agentic Access
  operation_count: 4
  slug: adsandagents-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 2
apis:
- description: 'Anonymous Streamable HTTP MCP server exposing tools to list services and pricing, read case studies and reviews, check fit, search the site, ask the agency''s Google Ads and Meta Ads marketing corpus, '
  name: Ads & Agents MCP Server
  slug: mcp-server
- baseURL: https://adsandagents.com
  baseurl_source: declared
  description: The Agents.json API from Ads & Agents, for agents.json.
  name: Ads & Agents Agents.json API
  slug: adsandagents-com-agents-json-api
- baseURL: https://adsandagents.com
  baseurl_source: declared
  description: The Fit Check API from Ads & Agents, for fit check.
  name: Ads & Agents Fit Check API
  slug: adsandagents-com-fit-check-api
- baseURL: https://adsandagents.com
  baseurl_source: declared
  description: The Mcp API from Ads & Agents, for mcp.
  name: Ads & Agents MCP API
  slug: adsandagents-com-mcp-api
- baseURL: https://adsandagents.com
  baseurl_source: declared
  description: The .well Known API from Ads & Agents, for .well known.
  name: Ads & Agents .well Known API
  slug: adsandagents-com-well-known-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/adsandagents-com/agentic-access/adsandagents-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adsandagents-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/adsandagents-com/plans/adsandagents-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adsandagents-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adsandagents-com/rules/adsandagents-com-rules.yml
  title: ''
  type: Spectral
  url: rules/adsandagents-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/adsandagents-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/adsandagents-com/conventions/adsandagents-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adsandagents-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/adsandagents-com/authentication/adsandagents-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adsandagents-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/adsandagents-com/conformance/adsandagents-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adsandagents-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adsandagents-com/llms/adsandagents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adsandagents-com-llms.txt
- group: other
  href: https://artifacts.apis.io/adsandagents-com/a2a/adsandagents-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/adsandagents-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/adsandagents-com/well-known/adsandagents-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adsandagents-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adsandagents-com/hosts/adsandagents-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/adsandagents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adsandagents-com/vendors/adsandagents-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/adsandagents-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adsandagents-com/security/adsandagents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adsandagents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adsandagents.com/
- group: docs
  title: ''
  type: Documentation
  url: https://adsandagents.com/agent-brief.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adsandagents.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adsandagents.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://adsandagents.com/#creative-pricing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://adsandagents.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adsandagents
created: '2026-12-23'
description: 'Ads & Agents is a senior-led UK marketing agency running Meta ads, Google Ads, creative and email for ecommerce, lead-gen and startup brands, with its own AI agents (Studio, Media Desk and Ads Desk) handling daily checks, drafting and reporting. It publishes an agent-facing surface on adsandagents.com: a read-only OpenAPI for site search, a fit check and structured facts, an anonymous remote MCP server, an A2A agent card, llms.txt and an RFC 9727 api-catalog.'
image: https://adsandagents.com/assets/share-2026-12-18.png
layout: provider
mcp_servers:
- description: Remote MCP server at adsandagents.com; 12 tools listed.
  name: Ads & Agents MCP server
  slug: adsandagents
modified: '2026-12-23'
name: Ads & Agents
nav: Providers
network: true
overview: 'Ads & Agents publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents.json API, Fit Check API, MCP API, and 2 more. Tagged areas include Company, Marketing, Advertising, AI Agents, and MCP.


  The Ads & Agents catalog on APIs.io includes 1 Spectral governance ruleset.


  Ads & Agents'' developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Ads & Agents Plans Pricing
  plan_count: 3
  slug: adsandagents-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Ads & Agents Rate Limits
  slug: adsandagents-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Ads & Agents API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: adsandagents-com-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ads & Agents Authentication
  slug: adsandagents-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ads & Agents Domain Security
  slug: adsandagents-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: adsandagents-com-check-fit
  slug: adsandagents-com-check-fit
  url: https://artifacts.apis.io/adsandagents-com/skills/adsandagents-com-check-fit.md
- name: adsandagents-com-research-the-agency
  slug: adsandagents-com-research-the-agency
  url: https://artifacts.apis.io/adsandagents-com/skills/adsandagents-com-research-the-agency.md
slug: adsandagents-com
tags:
- Company
- Marketing
- Advertising
- AI Agents
- MCP
- A2A
- United Kingdom
website: https://adsandagents.com/
---
