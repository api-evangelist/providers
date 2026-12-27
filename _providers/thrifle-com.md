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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thrifle.com/terms-conditions
- group: design
  href: https://artifacts.apis.io/thrifle-com/conformance/thrifle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thrifle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thrifle-com/mcp/thrifle-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thrifle-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thrifle-com/well-known/thrifle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thrifle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thrifle-com/hosts/thrifle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thrifle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thrifle-com/vendors/thrifle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thrifle-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://thrifle.com/signin
- group: other
  title: ''
  type: Leadership
  url: https://thrifle.com/about/team/haider-e
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thrifle
- group: auth
  href: https://artifacts.apis.io/thrifle-com/security/thrifle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrifle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thrifle.com/
- group: company
  title: ''
  type: Blog
  url: https://thrifle.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thrifle.com/privacy-policy
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.thrifle.com/openapi.json
  - status: 404
    url: https://api.thrifle.com/graphql
  - status: 404
    url: https://api.thrifle.com/asyncapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Thrifle is a US shopping‑intelligence site that aggregates deals, return‑policy data, discounts, and price‑match information for over 2,100 retailers. It provides a searchable database of store policies, original data studies, and practical tools to help shoppers make informed purchasing decisions. The platform also offers a free iOS app, blog articles, and various calculators to assist users in evaluating deals and savings.
image: https://thrifle.com/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.thrifle.com.
  name: Thrifle MCP Server
  slug: thrifle-com-mcp-yml
modified: '2026-11-26'
name: Thrifle
nav: Providers
network: true
overview: 'Thrifle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Shopping Intelligence, Return Policies, Price Match, Military Discounts, and Student Discounts.


  Thrifle''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 18.4
      score: 15.4
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thrifle Domain Security
  slug: thrifle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: thrifle-com
tags:
- Shopping Intelligence
- Return Policies
- Price Match
- Military Discounts
- Student Discounts
- Retail Deals
- Consumer Guides
website: https://thrifle.com/
---
