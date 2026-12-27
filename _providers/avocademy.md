---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Shopify-operated Universal Commerce Protocol MCP server served on Avocademy's storefront host. It lets agents search and look up Avocademy's course products, build carts, prepare and complete buyer-au
  name: Avocademy Storefront UCP MCP Server
  slug: storefront-ucp-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/avocademy/plans/avocademy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avocademy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/avocademy/llms/avocademy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avocademy-llms.txt
- group: agent
  href: https://artifacts.apis.io/avocademy/mcp/avocademy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avocademy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/avocademy/well-known/avocademy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avocademy-well-known.yml
- group: other
  href: https://artifacts.apis.io/avocademy/hosts/avocademy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avocademy-hosts.yml
- group: other
  href: https://artifacts.apis.io/avocademy/vendors/avocademy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avocademy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/avocademy/security/avocademy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avocademy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avocademy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.avocademy.com/blogs/the-guac
- group: company
  title: ''
  type: Newsroom
  url: https://www.avocademy.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://courses.avocademy.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.avocademy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avocademy.com/policies/terms-of-service
coverage:
  checked: '2026-12-09'
  detail: 'Avocademy operates no API of its own: every machine-readable surface on www.avocademy.com (llms.txt/agents.md, /.well-known/ucp, the UCP MCP server at /api/ucp/mcp, products.json) is Shopify''s storefront platform, and its course site courses.avocademy.com is a Kajabi tenancy.'
  evidence:
  - status: 200
    url: https://www.avocademy.com/llms.txt
  - status: 200
    url: https://www.avocademy.com/.well-known/ucp
  - status: 200
    url: https://www.avocademy.com/api/ucp/mcp
  - status: 404
    url: https://www.avocademy.com/api/mcp
  - status: 200
    url: https://courses.avocademy.com/
  reason: tenant-only
  state: none
created: '2026-12-09'
description: 'Avocademy is a Y Combinator-backed online UX/UI design bootcamp that sells mentor-led programs such as the UX/UI Design Career Accelerator, UX/UI Design for AI Products and career services, with a free introductory UX design course hosted on Kajabi at courses.avocademy.com. Its storefront runs on Shopify, so the only machine-readable surfaces under its hostname are Shopify''s: an agent-facing llms.txt/agents.md, a Universal Commerce Protocol profile at /.well-known/ucp, and a hosted UCP MCP server for catalog search, carts and checkout. Avocademy publishes no API of its own.'
layout: provider
mcp_servers:
- description: Remote MCP server at www.avocademy.com; 14 tools listed.
  name: Avocademy MCP Server
  slug: universal-commerce
modified: '2026-12-09'
name: Avocademy
nav: Providers
network: true
overview: 'Avocademy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, UX Design, Bootcamp, and E-Learning.


  Avocademy''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Avocademy Plans Pricing
  plan_count: 7
  slug: avocademy-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Avocademy Rate Limits
  slug: avocademy-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Avocademy Domain Security
  slug: avocademy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avocademy
tags:
- Company
- Education
- UX Design
- Bootcamp
- E-Learning
- E-Commerce
- MCP
- Universal Commerce Protocol
website: https://www.avocademy.com/
---
