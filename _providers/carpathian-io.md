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
    agent_card: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Carpathian's public, read-only, unauthenticated endpoints for AI assistants as documented in its agent kit (AGENTS.md and README on GitHub), a Streamable HTTP MCP server at https://carpathian.io/mcp (
  name: Carpathian Public Agent Endpoints
  slug: carpathian-public-endpoints
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/carpathian-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/carpathian-io/conventions/carpathian-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carpathian-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/carpathian-io/authentication/carpathian-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carpathian-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/carpathian-io/mcp/carpathian-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/carpathian-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/carpathian-io/hosts/carpathian-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/carpathian-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/carpathian-io/vendors/carpathian-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/carpathian-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/carpathian-io/packages/carpathian-io-packages.yml
  title: ''
  type: SDKs
  url: packages/carpathian-io-packages.yml
- group: build
  href: https://artifacts.apis.io/carpathian-io/packages/carpathian-io-packages.yml
  title: ''
  type: Packages
  url: packages/carpathian-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/carpathian-io/security/carpathian-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carpathian-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carpathian.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anotha-ops
created: '2026-12-24'
description: Carpathian is an agency serving law firms with two services, AI search optimisation (getting firms recommended by AI assistants, plus SEO, starting with a free AI search audit and continuing on a monthly retainer) and cybersecurity/penetration testing of law firms' systems with a report and retest. Work is quoted after a scoping call; there is no published price list. For AI assistants it publishes a read-only, unauthenticated MCP server at carpathian.io/mcp, listed in the official MCP Registry as io.carpathian/site, and an open-source agent kit on GitHub with skills, AGENTS.md and an Agent Plugin.
image: https://avatars.githubusercontent.com/u/362960852?v=4
layout: provider
mcp_servers:
- description: Read-only facts about Carpathian's AI search and security services for law firms.
  name: Carpathian MCP Server
  slug: io-carpathian-site
modified: '2026-12-24'
name: Carpathian
nav: Providers
network: true
overview: 'Carpathian is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Law Firms, AI Search Optimization, Cybersecurity, and Penetration Testing.


  Carpathian''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Carpathian Plans Pricing
  plan_count: 0
  slug: carpathian-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Carpathian Rate Limits
  slug: carpathian-io-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Carpathian Authentication
  slug: carpathian-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Carpathian Domain Security
  slug: carpathian-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: carpathian
  slug: carpathian-io-carpathian
  url: https://artifacts.apis.io/carpathian-io/skills/carpathian-io-carpathian.md
- name: law-firm-ai-search-audit
  slug: carpathian-io-law-firm-ai-search-audit
  url: https://artifacts.apis.io/carpathian-io/skills/carpathian-io-law-firm-ai-search-audit.md
- name: law-firm-security-testing
  slug: carpathian-io-law-firm-security-testing
  url: https://artifacts.apis.io/carpathian-io/skills/carpathian-io-law-firm-security-testing.md
slug: carpathian-io
tags:
- Company
- Law Firms
- AI Search Optimization
- Cybersecurity
- Penetration Testing
- SEO
- MCP
- Agent Skills
website: https://carpathian.io/
---
