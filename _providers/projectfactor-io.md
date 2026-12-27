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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FACTOR — Integer Factorization Bounties Agentic Access
  operation_count: 12
  slug: projectfactor-io-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://projectfactor.io
  baseurl_source: declared
  description: The Bounties API from FACTOR — Integer Factorization Bounties, for bounties.
  name: FACTOR — Integer Factorization Bounties Bounties API
  slug: projectfactor-io-bounties-api
- baseURL: https://projectfactor.io
  baseurl_source: declared
  description: The Bounty Requests API from FACTOR — Integer Factorization Bounties, for bounty requests.
  name: FACTOR — Integer Factorization Bounties Bounty Requests API
  slug: projectfactor-io-bounty-requests-api
- baseURL: https://projectfactor.io
  baseurl_source: declared
  description: The Capabilities API from FACTOR — Integer Factorization Bounties, for capabilities.
  name: FACTOR — Integer Factorization Bounties Capabilities API
  slug: projectfactor-io-capabilities-api
- baseURL: https://projectfactor.io
  baseurl_source: declared
  description: The Clients API from FACTOR — Integer Factorization Bounties, for clients.
  name: FACTOR — Integer Factorization Bounties Clients API
  slug: projectfactor-io-clients-api
- baseURL: https://projectfactor.io
  baseurl_source: declared
  description: The Openapi.json API from FACTOR — Integer Factorization Bounties, for openapi.json.
  name: FACTOR — Integer Factorization Bounties Openapi.json API
  slug: projectfactor-io-openapi-json-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/projectfactor-io/agentic-access/projectfactor-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/projectfactor-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/projectfactor-io/rules/projectfactor-io-rules.yml
  title: ''
  type: Spectral
  url: rules/projectfactor-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/projectfactor-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/projectfactor-io/conventions/projectfactor-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/projectfactor-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/projectfactor-io/conventions/projectfactor-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/projectfactor-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/projectfactor-io/errors/projectfactor-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/projectfactor-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/projectfactor-io/conformance/projectfactor-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/projectfactor-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/projectfactor-io/llms/projectfactor-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projectfactor-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/projectfactor-io/mcp/projectfactor-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/projectfactor-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/projectfactor-io/hosts/projectfactor-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/projectfactor-io-hosts.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://projectfactor.io/knowledge/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://projectfactor.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProjectFACTOR
- group: docs
  title: ''
  type: Documentation
  url: https://projectfactor.io/docs
- group: company
  title: ''
  type: Blog
  url: https://projectfactor.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://projectfactor.io/docs/api
- group: auth
  href: https://artifacts.apis.io/projectfactor-io/authentication/projectfactor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/projectfactor-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/projectfactor-io/security/projectfactor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectfactor-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projectfactor.io/
created: '2026-12-24'
description: FACTOR — Integer Factorization Bounties is a decentralized infrastructure protocol that rewards real mathematical problem‑solving through useful proof‑of‑work. It transforms cryptographic mining into an open marketplace for integer factorization, accessible to researchers, miners, developers, and institutions. The platform offers a bounty system where users can submit integer factorization challenges, set rewards, and earn tokens for solving them. FACTOR also provides APIs and MCP endpoints for integrating factoring services into applications, enabling AI agents, and supporting enterprise use cases. The project is open‑source, community‑driven, and aims to advance post‑quantum research while providing practical utility.
image: https://projectfactor.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at projectfactor.io.
  name: FACTOR — Integer Factorization Bounties MCP Server
  slug: projectfactor-io-mcp-yml
modified: '2026-12-24'
name: FACTOR — Integer Factorization Bounties
nav: Providers
network: true
overview: 'FACTOR — Integer Factorization Bounties publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bounties API, Bounty Requests API, Capabilities API, and 2 more. Tagged areas include Company, Blockchain, Cryptography, and Bounty.


  The FACTOR — Integer Factorization Bounties catalog on APIs.io includes 1 Spectral governance ruleset.


  FACTOR — Integer Factorization Bounties'' developer surface includes documentation, engineering blog, API reference, authentication, and 15 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: FACTOR — Integer Factorization Bounties API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: projectfactor-io-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.22
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 53.7
    developer_ergonomics: 32.0
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FACTOR — Integer Factorization Bounties Authentication
  slug: projectfactor-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FACTOR — Integer Factorization Bounties Domain Security
  slug: projectfactor-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: projectfactor-io-create-and-publish-bounty
  slug: projectfactor-io-create-and-publish-bounty
  url: https://artifacts.apis.io/projectfactor-io/skills/projectfactor-io-create-and-publish-bounty.md
slug: projectfactor-io
tags:
- Company
- Blockchain
- Cryptography
- Bounty
website: https://projectfactor.io/
---
