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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: UNRENT Agentic Access
  operation_count: 7
  slug: unrent-xyz-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://unrent.xyz/api/v1
  baseurl_source: declared
  description: The Embed API from UNRENT, for embed.
  name: UNRENT Embed API
  slug: unrent-xyz-embed-api
- baseURL: https://unrent.xyz/api/v1
  baseurl_source: declared
  description: The Portfolio API from UNRENT, for portfolio.
  name: UNRENT Portfolio API
  slug: unrent-xyz-portfolio-api
- baseURL: https://unrent.xyz/api/v1
  baseurl_source: declared
  description: The Reclaim API from UNRENT, for reclaim.
  name: UNRENT Reclaim API
  slug: unrent-xyz-reclaim-api
- baseURL: https://unrent.xyz/api/v1
  baseurl_source: declared
  description: The Rent Status API from UNRENT, for rent status.
  name: UNRENT Rent Status API
  slug: unrent-xyz-rent-status-api
- baseURL: https://unrent.xyz/api/v1
  baseurl_source: declared
  description: The Scan API from UNRENT, for scan.
  name: UNRENT Scan API
  slug: unrent-xyz-scan-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/unrent-xyz/capabilities/unrent-xyz-capability-edges.yml
  title: UNRENT Business Capability Map
  type: CapabilityMap
  url: capabilities/unrent-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unrent-xyz/agentic-access/unrent-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unrent-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unrent-xyz/rules/unrent-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/unrent-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/unrent-xyz/errors/unrent-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unrent-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unrent-xyz/conformance/unrent-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unrent-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unrent-xyz/llms/unrent-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unrent-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/unrent-xyz/mcp/unrent-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unrent-xyz-mcp.yml
- group: auth
  href: https://artifacts.apis.io/unrent-xyz/well-known/unrent-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unrent-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/unrent-xyz/well-known/unrent-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unrent-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/unrent-xyz/hosts/unrent-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unrent-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/unrent-xyz/vendors/unrent-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unrent-xyz-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://unrent.xyz/security
- group: auth
  href: https://artifacts.apis.io/unrent-xyz/security/unrent-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unrent-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unrent-xyz/security/unrent-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unrent-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unrent.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://unrent.xyz/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unrent.xyz/developers
- group: docs
  title: ''
  type: APIReference
  url: https://unrent.xyz/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://unrent.xyz/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://unrent.xyz/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unrentsol
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/unrent-xyz/workspace
created: '2026-11-27'
description: UNRENT is a Solana‑based service that helps users reclaim excess SOL that remains locked in old token accounts after rent reductions. By scanning public blockchain data without needing private keys, UNRENT identifies over‑collateralized accounts and enables non‑custodial reclamation of the surplus SOL directly to the user’s wallet. The platform also offers token‑holder rewards, fee discounts, and alerts for upcoming rent‑reduction events, all while maintaining a read‑only, secure interaction with the Solana network.
image: https://unrent.xyz/_app/immutable/assets/og.CGbmLn-C.png
layout: provider
mcp_servers:
- description: Remote MCP server at unrent.xyz.
  name: UNRENT MCP Server
  slug: unrent-xyz-mcp-yml
modified: '2026-11-27'
name: UNRENT
nav: Providers
network: true
overview: 'UNRENT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Embed API, Portfolio API, Reclaim API, and 2 more. Tagged areas include Blockchain, Solana, Finance, Cryptocurrency, and Reclamation.


  The UNRENT catalog on APIs.io includes 1 Spectral governance ruleset.


  UNRENT''s developer surface includes documentation, API reference, getting-started guide, support, and 18 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: UNRENT API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 1
  slug: unrent-xyz-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: UNRENT Domain Security
  slug: unrent-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UNRENT Vulnerability Disclosure
  slug: unrent-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: unrent
  slug: unrent-xyz-skill
  url: https://artifacts.apis.io/unrent-xyz/skills/unrent-xyz-skill.md
slug: unrent-xyz
tags:
- Blockchain
- Solana
- Finance
- Cryptocurrency
- Reclamation
website: https://unrent.xyz/
---
