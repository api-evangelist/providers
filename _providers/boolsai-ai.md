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
    agent_card: false
    agent_skills: false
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Remote MCP server that runs a live tech-stack scan of any public website and returns its external hosts, inline script signatures, routes, vendors, account IDs and JSON-LD organisation block.
  name: Boolsai Scan
  slug: scan
- description: Remote MCP server over a pre-indexed directory of ecommerce sites, queryable by vendor, account ID, country, city, market, founder and stack archetype, with site dossiers and site comparison.
  name: Boolsai Directory
  slug: directory
- description: Remote MCP server for parallel regex search across the corpus of every Boolsai scan, used to discover vendor patterns, account IDs and tracking signals that are not pre-indexed.
  name: Boolsai Grep
  slug: grep
- description: Remote quant-research MCP server that looks for tradeable signals in public-company website stack changes, benchmarked against SPY, with event dossiers, historical scans and ticker history.
  name: Boolsai Signals
  slug: signals
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/boolsai-ai/authentication/boolsai-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boolsai-ai-authentication.yml
- group: other
  href: https://artifacts.apis.io/boolsai-ai/hosts/boolsai-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/boolsai-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/boolsai-ai/vendors/boolsai-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/boolsai-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boolsai-ai/security/boolsai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boolsai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boolsai.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Boolsai-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Boolsai-ai/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Boolsai-ai/mcp/blob/main/README.md
- group: operate
  title: ''
  type: Support
  url: mailto:founder@boolsai.ai
created: '2026-12-24'
description: 'Boolsai (Boolsai.ai) builds stack-intelligence MCP servers for AI agents: live, no-auth access to the tech stack of public commerce websites (vendors, account IDs, inline script signatures, JSON-LD), a pre-indexed directory of ecommerce sites by vendor, city, market and founder, regex search across its historical scan corpus, and a quant-research layer that turns public-company website stack changes into tradeable signals. The servers are published to the official MCP Registry under the ai.boolsai namespace and run on Cloudflare Workers. Formerly recorded here as ''Boolsai Directory'', the title of one of its four servers.'
layout: provider
mcp_servers:
- description: Remote MCP server at boolsai.ai; 23 tools listed.
  name: Boolsai MCP server suite
  slug: boolsai-mcp-server-suite
modified: '2026-12-24'
name: Boolsai
nav: Providers
network: true
overview: 'Boolsai is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, E-Commerce, Technographics, and Competitive Intelligence.


  Boolsai''s developer surface includes authentication, documentation, support, and 6 more developer resources.'
plans:
- name: Boolsai Plans Pricing
  plan_count: 0
  slug: boolsai-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Boolsai Rate Limits
  slug: boolsai-ai-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 12.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 70.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Boolsai Authentication
  slug: boolsai-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Boolsai Domain Security
  slug: boolsai-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boolsai-ai
tags:
- Company
- MCP
- E-Commerce
- Technographics
- Competitive Intelligence
- Web Scanning
- Quant Research
- Artificial Intelligence
website: https://boolsai.ai/
---
