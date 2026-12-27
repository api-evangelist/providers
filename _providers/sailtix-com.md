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
api_count: 1
apis:
- description: Sailtix provides booking APIs for fast boat tickets across Indonesia. Documentation is available at the Guides page.
  name: Sailtix API
  slug: sailtix-api
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://sailtix.com/guides
- group: design
  href: https://artifacts.apis.io/sailtix-com/conformance/sailtix-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sailtix-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sailtix-com/llms/sailtix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sailtix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sailtix-com/mcp/sailtix-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sailtix-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/sailtix-com/hosts/sailtix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sailtix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sailtix-com/vendors/sailtix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sailtix-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sailtix
- group: auth
  href: https://artifacts.apis.io/sailtix-com/security/sailtix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sailtix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sailtix.com/
- group: company
  title: ''
  type: Blog
  url: https://sailtix.com/blog
- group: operate
  title: ''
  type: Support
  url: https://sailtix.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://sailtix.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sailtix.com/support/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sailtix.com/support/privacy-policy
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC specs were discovered despite documentation pages.
  evidence:
  - status: 200
    url: https://sailtix.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Sailtix provides a platform for booking fast boat tickets across Indonesia, offering instant confirmation, competitive pricing, and trusted operators. Users can easily travel between popular destinations such as Bali, Gili Islands, Nusa Penida, and Lombok, skipping harbor lines and enjoying a seamless booking experience.
image: https://sailtix.com/cdn-cgi/imagedelivery/ZsO2aG2SdYPyU25oNArcZw/5176dc68-1e8e-4a01-f4ab-780885660a00/hero
layout: provider
mcp_servers:
- description: Remote MCP server at sailtix.com.
  name: Sailtix MCP Server
  slug: sailtix-com-mcp-yml
modified: '2026-11-23'
name: Sailtix
nav: Providers
network: true
overview: 'Sailtix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Booking, Indonesia, Boats, and Transportation.


  Sailtix''s developer surface includes documentation, engineering blog, support, pricing, and 10 more developer resources.'
plans:
- name: Sailtix Plans Pricing
  plan_count: 0
  slug: sailtix-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Sailtix Domain Security
  slug: sailtix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sailtix-com
tags:
- Travel
- Booking
- Indonesia
- Boats
- Transportation
website: https://sailtix.com/
---
