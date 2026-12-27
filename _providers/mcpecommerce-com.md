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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mcpecommerce-com/llms/mcpecommerce-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpecommerce-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcpecommerce-com/well-known/mcpecommerce-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpecommerce-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpecommerce-com/hosts/mcpecommerce-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpecommerce-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpecommerce-com/vendors/mcpecommerce-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpecommerce-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpecommerce.com/terms
- group: auth
  title: ''
  type: Security
  url: https://mcpecommerce.com/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpecommerce.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://mcpecommerce.com/articles/shopify-mcp-server-url-storefront-endpoint-and-setup-fixes
- group: auth
  href: https://artifacts.apis.io/mcpecommerce-com/security/mcpecommerce-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpecommerce-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpecommerce.com/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.mcpecommerce.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MCP Ecommerce is a guide and directory for the Model Context Protocol (MCP) tailored to e‑commerce platforms. It provides plain‑English articles, platform‑specific guides, and a curated directory of MCP servers for merchants, marketers, and agencies. Operated by Reaktion ApS in Copenhagen, the site aims to explain MCP capabilities, list supported tools, and outline data handling, privacy, and terms of service.
image: https://mcpecommerce.com/opengraph-image?4c9b09b0a15f2ae3
layout: provider
modified: '2026-11-18'
name: MCP Ecommerce
nav: Providers
network: true
overview: 'MCP Ecommerce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Guides, Directory, MCP, E-Commerce, and Advertising.


  MCP Ecommerce''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpecommerce-com/mcpecommerce-com-2026-12-08T230436.png
security:
- kind: domain-security
  name: MCP Ecommerce Domain Security
  slug: mcpecommerce-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mcpecommerce-com
tags:
- Guides
- Directory
- MCP
- E-Commerce
- Advertising
- Analytics
- Email and CRM
- Payments
website: https://mcpecommerce.com/
---
