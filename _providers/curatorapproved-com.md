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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 17.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, unauthenticated, read-only access to The Curator's catalog of products, music, videos and things for making, published as a static JSON catalog (catalog.json) described by a JSON Schema (draft
  name: The Curator Public Catalog and MCP Server
  slug: the-curator-catalog
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/curatorapproved-com/rate-limits/curatorapproved-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/curatorapproved-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/curatorapproved-com/components/curatorapproved-com-components.yml
  title: ''
  type: Components
  url: components/curatorapproved-com-components.yml
- group: design
  href: https://artifacts.apis.io/curatorapproved-com/conventions/curatorapproved-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/curatorapproved-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/curatorapproved-com/conventions/curatorapproved-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curatorapproved-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/curatorapproved-com/authentication/curatorapproved-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curatorapproved-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/curatorapproved-com/lifecycle/curatorapproved-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/curatorapproved-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curatorapproved-com/lifecycle/curatorapproved-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curatorapproved-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curatorapproved-com/conformance/curatorapproved-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curatorapproved-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/curatorapproved-com/llms/curatorapproved-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curatorapproved-com-llms.txt
- group: other
  href: https://artifacts.apis.io/curatorapproved-com/hosts/curatorapproved-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curatorapproved-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/curatorapproved-com/vendors/curatorapproved-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curatorapproved-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/curatorapproved-com/security/curatorapproved-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curatorapproved-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curatorapproved.com/
- group: docs
  title: Connect an agent
  type: Documentation
  url: https://curatorapproved.com/connect/
- group: start
  title: ''
  type: GettingStarted
  url: https://curatorapproved.com/connect/
- group: company
  title: ''
  type: About
  url: https://curatorapproved.com/about/
- group: agent
  title: ''
  type: LLMSTxt
  url: https://curatorapproved.com/llms.txt
- group: agent
  title: The Curator remote MCP server (Streamable HTTP, no auth)
  type: MCPServer
  url: https://curatorapproved.com/api/mcp
- group: other
  title: ''
  type: JSONCatalog
  url: https://curatorapproved.com/catalog.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://curatorapproved.com/catalog.schema.json
- group: other
  title: ''
  type: RSSFeed
  url: https://curatorapproved.com/feed.xml
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/curator_approved/
created: '2026-11-04'
description: 'The Curator (curatorapproved.com) is a personal, publicly indexed collection of products, music, videos and things for making, chosen through an editorial eye. Entries cite maker, merchant and release sources, with dated price observations, disclosed referral links, and AI-generated product illustrations that are labelled as such. The site exposes its catalog for agents: a public JSON catalog with a JSON Schema, RSS feeds per category, an llms.txt index, and a remote, unauthenticated, read-only MCP server (Streamable HTTP at https://curatorapproved.com/api/mcp) with search_curator, get_curator_item and render_curator_items tools.'
image: https://curatorapproved.com/assets/dry-cleaning-secret-love-art.jpg
json_schemas:
- name: The Curator public catalog v1
  property_count: 6
  slug: curatorapproved-com-catalog
layout: provider
mcp_servers:
- description: ''
  name: The Curator remote MCP server (Streamable HTTP, no auth)
  slug: the-curator-remote-mcp-server-streamable-http-no-auth
modified: '2026-11-04'
name: The Curator
nav: Providers
network: true
overview: 'The Curator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Curation, Product Discovery, Music, and Video.


  The Curator''s developer surface includes authentication, documentation, getting-started guide, and 19 more developer resources.'
plans:
- name: The Curator Plans Pricing
  plan_count: 0
  slug: curatorapproved-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: The Curator Rate Limits
  slug: curatorapproved-com-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 23.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.95
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.0
    catalog_earned_first_party: 8.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: The Curator Authentication
  slug: curatorapproved-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: The Curator Domain Security
  slug: curatorapproved-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: curatorapproved-com
tags:
- Company
- Curation
- Product Discovery
- Music
- Video
- Maker
- MCP
- Catalog
- RSS
website: https://curatorapproved.com/
---
