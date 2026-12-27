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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public, unauthenticated JSON endpoint documented in the site's llms.txt that returns a slim machine-readable rendition of a tutorial by slug (title, TL;DR, steps as plain prose, difficulty, project ti
  name: Crafting Step by Step Citation API
  slug: citation-api
- description: Streamable-HTTP MCP server with no authentication, advertised in llms.txt and /.well-known/mcp.json, exposing tools to search, browse and fetch craft tutorials and to request a missing tutorial.
  name: Crafting Step by Step MCP Server
  slug: mcp-server
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/craftingstepbystep-com/errors/craftingstepbystep-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/craftingstepbystep-com-problem-types.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.craftingstepbystep.com/painting/how-to-use-a-wet-palette
- group: design
  href: https://artifacts.apis.io/craftingstepbystep-com/conventions/craftingstepbystep-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/craftingstepbystep-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/craftingstepbystep-com/authentication/craftingstepbystep-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/craftingstepbystep-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/craftingstepbystep-com/conformance/craftingstepbystep-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/craftingstepbystep-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/craftingstepbystep-com/llms/craftingstepbystep-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/craftingstepbystep-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/craftingstepbystep-com/mcp/craftingstepbystep-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/craftingstepbystep-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/craftingstepbystep-com/hosts/craftingstepbystep-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/craftingstepbystep-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/craftingstepbystep-com/vendors/craftingstepbystep-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/craftingstepbystep-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.craftingstepbystep.com/llms.txt
- group: start
  title: ''
  type: Login
  url: https://www.craftingstepbystep.com/sign-in
- group: auth
  href: https://artifacts.apis.io/craftingstepbystep-com/security/craftingstepbystep-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/craftingstepbystep-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.craftingstepbystep.com/
- group: company
  title: ''
  type: About
  url: https://www.craftingstepbystep.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.craftingstepbystep.com/privacy
- group: other
  title: ''
  type: DMCA
  url: https://www.craftingstepbystep.com/dmca
- group: other
  href: https://artifacts.apis.io/craftingstepbystep-com/privacy/craftingstepbystep-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/craftingstepbystep-com-privacy-policy.yml
created: '2026-11-04'
description: 'Crafting Step by Step (CSBS) is an independently owned and operated tutorial site that turns the best how-to videos into clear written, step-by-step tutorials: every step numbered, illustrated with images from the original video and stamped with a timestamp, with credit and a link back to the creator. Its catalog covers crafts such as knitting, crochet, sewing, embroidery, card making, paper crafts, jewelry making, resin art and drawing, plus beginner guides, learning paths and product picks. It was surfaced via the MCP registry and its site answers at /api/mcp with a POST-only MCP server.'
examples:
- key_count: 19
  name: Crafting Step by Step Citation How To Knit A Sweater Example
  slug: craftingstepbystep-com-citation-how-to-knit-a-sweater-example
image: https://www.craftingstepbystep.com/brand/csbs-icon-512.png
json_schemas:
- name: Craftingstepbystep Com Mcp Tools List
  property_count: 0
  slug: craftingstepbystep-com-mcp-tools-list
layout: provider
mcp_servers:
- description: Search, browse, and fetch step-by-step craft tutorials from Crafting Step by Step. Every tutorial includes numbered steps with images, source-video credit (with deep-link timestamps), tools and materi
  name: Crafting Step by Step MCP Server
  slug: craftingstepbystep-mcp
modified: '2026-11-04'
name: Crafting Step by Step
nav: Providers
network: true
overview: 'Crafting Step by Step is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crafts, Tutorials, How-To, and DIY.


  Crafting Step by Step''s developer surface includes getting-started guide, authentication, documentation, and 14 more developer resources.'
plans:
- name: Crafting Step by Step Plans Pricing
  plan_count: 0
  slug: craftingstepbystep-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Crafting Step by Step Rate Limits
  slug: craftingstepbystep-com-rate-limits
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 18.4
      score: 18.3
      weight: 0.15
    base: 24.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 16.3
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crafting Step by Step Authentication
  slug: craftingstepbystep-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Crafting Step by Step Domain Security
  slug: craftingstepbystep-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: craftingstepbystep-com
tags:
- Company
- Crafts
- Tutorials
- How-To
- DIY
- Education
- MCP
website: https://www.craftingstepbystep.com/
---
