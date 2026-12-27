---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
api_count: 1
apis:
- description: Read-only Streamable HTTP MCP server, with no authentication, that lets coding agents search the DevShelf.io catalog, fetch a tool's details, find alternatives and list categories (tools search_tools,
  name: DevShelf.io MCP Server
  slug: devshelf-io-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/devshelf-io/plans/devshelf-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devshelf-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/devshelf-io/components/devshelf-io-components.yml
  title: ''
  type: Components
  url: components/devshelf-io-components.yml
- group: design
  href: https://artifacts.apis.io/devshelf-io/conventions/devshelf-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/devshelf-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/devshelf-io/authentication/devshelf-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/devshelf-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/devshelf-io/llms/devshelf-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devshelf-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/devshelf-io/mcp/devshelf-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/devshelf-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/devshelf-io/hosts/devshelf-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/devshelf-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/devshelf-io/vendors/devshelf-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/devshelf-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://devshelf.io/resource/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://devshelf.io/resource/swagger
- group: auth
  href: https://artifacts.apis.io/devshelf-io/security/devshelf-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devshelf-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devshelf.io/
- group: docs
  title: ''
  type: Documentation
  url: https://devshelf.io/agents
- group: agent
  title: ''
  type: LlmsTxt
  url: https://devshelf.io/llms.txt
- group: company
  title: ''
  type: About
  url: https://devshelf.io/about
- group: operate
  title: ''
  type: Support
  url: https://devshelf.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devshelf.io/terms-of-service
- group: commercial
  title: ''
  type: LegalNotice
  url: https://devshelf.io/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devshelf.io/privacy-policy
created: '2026-12-24'
description: DevShelf.io is a hand-reviewed catalog of developer tools and resources (libraries, frameworks, SaaS products, APIs, design assets and learning resources) grouped by category, with pricing, feature tags and alternatives for each listing. Developers can browse, search or describe what they need in plain words via AI Search, and coding agents can query the catalog through a read-only, unauthenticated remote MCP server or through Markdown versions of every resource and category page. It is built and run by independent developer Yohann Butté in France under the name Arya Studio.
image: https://devshelf.io/og-image.png
layout: provider
mcp_servers:
- description: Official read-only, unauthenticated Streamable HTTP MCP server for the DevShelf.io catalog of developer tools. Documented in https://devshelf.io/llms.txt and https://devshelf.io/agents; initialize and
  name: DevShelf.io MCP Server
  slug: devshelf-io-mcp-server
modified: '2026-12-24'
name: DevShelf.io
nav: Providers
network: true
overview: 'DevShelf.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Directory, Catalog, and MCP.


  DevShelf.io''s developer surface includes authentication, changelog, API reference, documentation, support, and 14 more developer resources.'
plans:
- name: DevShelf.io Plans Pricing
  plan_count: 1
  slug: devshelf-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: DevShelf.io Rate Limits
  slug: devshelf-io-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 22.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DevShelf.io Authentication
  slug: devshelf-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: DevShelf.io Domain Security
  slug: devshelf-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: devshelf-io
tags:
- Company
- Developer Tools
- Directory
- Catalog
- MCP
- AI Agents
- Developer Resources
website: https://devshelf.io/
---
