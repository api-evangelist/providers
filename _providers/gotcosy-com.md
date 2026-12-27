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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documented at the Got Cosy guides page, providing hotel data via graph endpoints.
  name: Got Cosy API
  slug: got-cosy-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/gotcosy-com/conformance/gotcosy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gotcosy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gotcosy-com/llms/gotcosy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gotcosy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gotcosy-com/mcp/gotcosy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gotcosy-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/gotcosy-com/hosts/gotcosy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gotcosy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gotcosy-com/vendors/gotcosy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gotcosy-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gotcosy.com/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gotcosy.com/en/press
- group: docs
  title: ''
  type: Documentation
  url: https://gotcosy.com/en/guides
- group: company
  title: ''
  type: Blog
  url: https://gotcosy.com/en/blog
- group: auth
  href: https://artifacts.apis.io/gotcosy-com/security/gotcosy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gotcosy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gotcosy.com/
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://gotcosy.com/en/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Got Cosy is an AI‑powered hotel discovery platform that ranks hotels by cosy‑ness rather than star ratings. Using proprietary AI models, it scores each property from 0 to 10 on warmth, character and intimacy, helping travelers find truly comfortable stays. The service offers searchable city‑wide listings, detailed cosy metrics, and curated recommendations for a more personal travel experience.
image: https://gotcosy.com/opengraph-image?ef0ace4987b94408
layout: provider
mcp_servers:
- description: Remote MCP server at gotcosy.com.
  name: Got Cosy MCP Server
  slug: gotcosy-com-mcp-yml
modified: '2026-11-10'
name: Got Cosy
nav: Providers
network: true
overview: 'Got Cosy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cosiness, and Booking.


  Got Cosy''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gotcosy-com/gotcosy-com-2026-12-08T212948.png
security:
- kind: domain-security
  name: Got Cosy Domain Security
  slug: gotcosy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gotcosy-com
tags:
- Artificial Intelligence
- Cosiness
- Booking
website: https://gotcosy.com/
---
