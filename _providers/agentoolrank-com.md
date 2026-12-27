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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server providing tool integration for Agentoolrank.
  name: Agentoolrank MCP
  slug: agentoolrank-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/agentoolrank-com/llms/agentoolrank-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentoolrank-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentoolrank-com/hosts/agentoolrank-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentoolrank-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentoolrank-com/vendors/agentoolrank-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentoolrank-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentoolrank.com/tool/developer
- group: auth
  href: https://artifacts.apis.io/agentoolrank-com/security/agentoolrank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentoolrank-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentoolrank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agentoolrank.com/blueprint
- group: start
  title: ''
  type: GettingStarted
  url: https://agentoolrank.com/submit
- group: company
  title: ''
  type: Blog
  url: https://agentoolrank.com/weekly
- group: commercial
  title: ''
  type: Pricing
  url: https://agentoolrank.com/submit
- group: operate
  title: ''
  type: Support
  url: https://agentoolrank.com/search
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentoolrank.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentoolrank.com/privacy
created: '2026-11-01'
description: AgentoolRank is a directory that ranks open-source AI agent tools, MCP servers and frameworks by live GitHub and package-registry activity. It tracks over 600 tools, providing data-driven rankings, submission portals, and resources for developers building AI agents. The site offers blueprints, comparisons, weekly updates, and a marketplace for featured listings, helping users discover and evaluate AI agent tooling.
image: https://agentoolrank.com/opengraph-image?b673280379dfaeb8
layout: provider
modified: '2026-11-01'
name: AgentoolRank
nav: Providers
network: true
overview: 'AgentoolRank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Tools, Rankings, and Open Source.


  AgentoolRank''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AgentoolRank Domain Security
  slug: agentoolrank-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentoolrank-com
tags:
- Artificial Intelligence
- Directory
- Tools
- Rankings
- Open Source
website: https://agentoolrank.com/
---
