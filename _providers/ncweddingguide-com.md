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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: NC Wedding Guide Agentic Access
  operation_count: 3
  slug: ncweddingguide-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.ncweddingguide.com
  baseurl_source: declared
  description: The Directory API from NC Wedding Guide — 1 operation(s) for directory.
  name: NC Wedding Guide Directory API
  slug: ncweddingguide-com-directory-api
- baseURL: https://www.ncweddingguide.com
  baseurl_source: declared
  description: The Inquiries API from NC Wedding Guide — 1 operation(s) for inquiries.
  name: NC Wedding Guide Inquiries API
  slug: ncweddingguide-com-inquiries-api
- baseURL: https://www.ncweddingguide.com
  baseurl_source: declared
  description: The Vendors API from NC Wedding Guide — 1 operation(s) for vendors.
  name: NC Wedding Guide Vendors API
  slug: ncweddingguide-com-vendors-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/ncweddingguide-com/agentic-access/ncweddingguide-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ncweddingguide-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ncweddingguide-com/rules/ncweddingguide-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ncweddingguide-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ncweddingguide-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ncweddingguide-com/errors/ncweddingguide-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ncweddingguide-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ncweddingguide-com/conformance/ncweddingguide-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ncweddingguide-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ncweddingguide-com/llms/ncweddingguide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ncweddingguide-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ncweddingguide-com/mcp/ncweddingguide-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ncweddingguide-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ncweddingguide-com/hosts/ncweddingguide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ncweddingguide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ncweddingguide-com/vendors/ncweddingguide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ncweddingguide-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.ncweddingguide.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.ncweddingguide.com/guides
- group: auth
  href: https://artifacts.apis.io/ncweddingguide-com/security/ncweddingguide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncweddingguide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncweddingguide.com/
- group: company
  title: ''
  type: About
  url: https://www.ncweddingguide.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ncweddingguide.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ncweddingguide.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.ncweddingguide.com/support
created: '2026-11-19'
description: NC Wedding Guide is an independent directory focused on North Carolina weddings. It curates venues, vendors, and planning tools across the state’s regions, offering free listings without pay‑to‑play placements. The site provides budgeting calculators, guest‑list managers, and date pickers, plus guides and journal articles to help couples plan their weddings. Operated by local wedding planners, it aims to connect couples with vetted suppliers and inspire wedding ideas throughout North Carolina.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/attachments/og-images/162f7c36-f076-45af-b040-913e81358325
layout: provider
mcp_servers:
- description: Remote MCP server at www.ncweddingguide.com.
  name: NC Wedding Guide MCP Server
  slug: ncweddingguide-com-mcp-yml
modified: '2026-11-19'
name: NC Wedding Guide
nav: Providers
network: true
overview: 'NC Wedding Guide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Directory API, Inquiries API, and Vendors API. Tagged areas include Wedding, Directory, North Carolina, Vendors, and Planning.


  The NC Wedding Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  NC Wedding Guide''s developer surface includes API reference, support, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: NC Wedding Guide API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: ncweddingguide-com-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 47.1
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: NC Wedding Guide Domain Security
  slug: ncweddingguide-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search
  slug: ncweddingguide-com-search
  url: https://artifacts.apis.io/ncweddingguide-com/skills/ncweddingguide-com-search.md
slug: ncweddingguide-com
tags:
- Wedding
- Directory
- North Carolina
- Vendors
- Planning
website: https://www.ncweddingguide.com/
---
