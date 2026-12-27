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
    agent_card: conformant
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
    markdown_negotiation: true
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
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for The Quiet Protocol services (no public machine‑readable contract found)
  name: The Quiet Protocol API
  slug: the-quiet-protocol-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/thequietprotocol-com/security/thequietprotocol-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/thequietprotocol-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/thequietprotocol-com/llms/thequietprotocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thequietprotocol-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thequietprotocol-com/a2a/thequietprotocol-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/thequietprotocol-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/thequietprotocol-com/mcp/thequietprotocol-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thequietprotocol-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/thequietprotocol-com/well-known/thequietprotocol-com-thequietprotocol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thequietprotocol-com-thequietprotocol-security.txt
- group: auth
  href: https://artifacts.apis.io/thequietprotocol-com/well-known/thequietprotocol-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thequietprotocol-com-security.txt
- group: agent
  href: https://artifacts.apis.io/thequietprotocol-com/well-known/thequietprotocol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thequietprotocol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thequietprotocol-com/hosts/thequietprotocol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thequietprotocol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thequietprotocol-com/vendors/thequietprotocol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thequietprotocol-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thequietprotocol.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thequietprotocol.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.thequietprotocol.com/blog
- group: auth
  href: https://artifacts.apis.io/thequietprotocol-com/security/thequietprotocol-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thequietprotocol-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thequietprotocol-com/security/thequietprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thequietprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thequietprotocol.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite API reference page.
  evidence:
  - status: 404
    url: https://www.thequietprotocol.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: The Quiet Protocol is a founder‑led AI and marketing agency based in Toronto, serving service‑businesses across Canada and the United States. It builds practical AI‑driven digital experiences, automates client intake, booking, CRM, and workflow systems, and offers custom software development, website creation, and AI business automation solutions. Prices and scopes are published, and the company emphasizes distinctive design, connected operations, and client‑focused outcomes.
image: https://www.thequietprotocol.com/brand/the-quiet-protocol-social-2026-10.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.thequietprotocol.com.
  name: The Quiet Protocol MCP Server
  slug: thequietprotocol-com-mcp-yml
modified: '2026-11-26'
name: The Quiet Protocol
nav: Providers
network: true
overview: 'The Quiet Protocol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Agency, Toronto, and Service Business.


  The Quiet Protocol''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Quiet Protocol Domain Security
  slug: thequietprotocol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: The Quiet Protocol Vulnerability Disclosure
  slug: thequietprotocol-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thequietprotocol-com
tags:
- Artificial Intelligence
- Marketing
- Agency
- Toronto
- Service Business
website: https://www.thequietprotocol.com/
---
