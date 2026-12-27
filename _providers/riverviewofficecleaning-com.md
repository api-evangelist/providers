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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/riverviewofficecleaning-com/llms/riverviewofficecleaning-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riverviewofficecleaning-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/riverviewofficecleaning-com/mcp/riverviewofficecleaning-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/riverviewofficecleaning-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/riverviewofficecleaning-com/well-known/riverviewofficecleaning-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riverviewofficecleaning-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/riverviewofficecleaning-com/hosts/riverviewofficecleaning-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riverviewofficecleaning-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/riverviewofficecleaning-com/vendors/riverviewofficecleaning-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riverviewofficecleaning-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/riverviewofficecleaning-com/security/riverviewofficecleaning-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riverviewofficecleaning-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riverviewofficecleaning.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.riverviewofficecleaning.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riverviewofficecleaning.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.riverviewofficecleaning.com/terms-of-service/
- group: operate
  title: ''
  type: Contact
  url: https://www.riverviewofficecleaning.com/contact-us/
coverage:
  checked: '2026-11-23'
  detail: Riverview Office Cleaning provides cleaning services and does not expose a developer API.
  evidence:
  - status: 200
    url: https://www.riverviewofficecleaning.com/
  reason: not-a-software-company
  state: none
created: '2026-11-23'
description: Riverview Office Cleaning provides reliable small‑office cleaning services in Cuyahoga and Summit Counties. They specialize in offices under 2,000 sq ft, offering weekly cleaning of lobbies, conference rooms, kitchens, and restrooms with a consistent crew, no long‑term contracts, and a focus on first impressions. The family‑owned business is fully insured, bonded, and background‑checked, serving numerous Ohio communities.
image: https://www.riverviewofficecleaning.com/assets/images/hero-small-office-lobby.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.riverviewofficecleaning.com.
  name: Riverview Office Cleaning MCP Server
  slug: riverviewofficecleaning-com-mcp-yml
modified: '2026-11-23'
name: Riverview Office Cleaning
nav: Providers
network: true
overview: 'Riverview Office Cleaning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cleaning, Small Business, Ohio, Office Services, and Family Owned.


  Riverview Office Cleaning''s developer surface includes documentation and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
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
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Riverview Office Cleaning Domain Security
  slug: riverviewofficecleaning-com-domain-security
  summary_line: TLSv1.3
slug: riverviewofficecleaning-com
tags:
- Cleaning
- Small Business
- Ohio
- Office Services
- Family Owned
website: https://riverviewofficecleaning.com/
---
