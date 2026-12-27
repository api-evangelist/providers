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
    agent_card: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only catalog of AI agents, MCP servers, and agentic developer tools.
  name: Agent Switchboard Directory API
  slug: agent-switchboard-directory-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/agentswitchboard-dev/changelog/agentswitchboard-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentswitchboard-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentswitchboard-dev/conformance/agentswitchboard-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentswitchboard-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentswitchboard-dev/llms/agentswitchboard-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentswitchboard-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentswitchboard-dev/mcp/agentswitchboard-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentswitchboard-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentswitchboard-dev/hosts/agentswitchboard-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentswitchboard-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentswitchboard-dev/vendors/agentswitchboard-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentswitchboard-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentswitchboard.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://agentswitchboard.dev/categories/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentswitchboard.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://agentswitchboard.dev/changelog
- group: auth
  href: https://artifacts.apis.io/agentswitchboard-dev/security/agentswitchboard-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentswitchboard-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentswitchboard.dev/
- group: commercial
  href: https://artifacts.apis.io/agentswitchboard-dev/terms/agentswitchboard-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentswitchboard-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentswitchboard-dev/privacy/agentswitchboard-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentswitchboard-dev-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/agentswitchboard-dev/ai-preferences/agentswitchboard-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentswitchboard-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentswitchboard-dev/data-license/agentswitchboard-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentswitchboard-dev-data-license.yml
created: '2026-11-01'
description: Agent Switchboard is a curated directory of AI agents, MCP servers, and agentic developer tools. It lists 900 agents from 757 providers, offering API, MCP, CLI, or browser extension access, and provides a JSON index, MCP server, OpenAPI description, and plain-language guide for machine consumption. The site is maintained by Assaf Barnir and open source, with contact and submission forms for listings.
image: https://agentswitchboard.dev/opengraph-image?baab799a23582291
layout: provider
mcp_servers:
- description: Remote MCP server at agentswitchboard.dev.
  name: Agent Switchboard MCP Server
  slug: agentswitchboard-dev-mcp-yml
modified: '2026-11-01'
name: Agent Switchboard
nav: Providers
network: true
overview: 'Agent Switchboard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Agents, MCP, and OpenAPI.


  Agent Switchboard''s developer surface includes changelog, API reference, and 14 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 18.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/agentswitchboard-dev/agentswitchboard-dev-2026-12-08T091857.png
security:
- kind: domain-security
  name: Agent Switchboard Domain Security
  slug: agentswitchboard-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agentswitchboard-dev
tags:
- Artificial Intelligence
- Directory
- Agents
- MCP
- OpenAPI
- Company
website: https://agentswitchboard.dev/
---
