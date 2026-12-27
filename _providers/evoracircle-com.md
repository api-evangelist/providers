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
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/evoracircle-com/llms/evoracircle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evoracircle-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/evoracircle-com/mcp/evoracircle-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evoracircle-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/evoracircle-com/well-known/evoracircle-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evoracircle-com-security.txt
- group: agent
  href: https://artifacts.apis.io/evoracircle-com/well-known/evoracircle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evoracircle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/evoracircle-com/hosts/evoracircle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evoracircle-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evoracircle-com/vendors/evoracircle-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evoracircle-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evoracircle.com/terms
- group: auth
  title: ''
  type: Security
  url: https://evoracircle.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evoracircle.com/privacy
- group: start
  title: ''
  type: Login
  url: https://evoracircle.com/login
- group: auth
  href: https://artifacts.apis.io/evoracircle-com/security/evoracircle-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evoracircle-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evoracircle-com/security/evoracircle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evoracircle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evoracircle.com/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 200
    url: https://evoracircle.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EVORA is an Indonesian financial education platform offering free decision‑making tools, a decision‑loop system, and a community hub. It provides resources such as decision tools, orbit predictions, free products, and an academy to help users think clearly before acting. The site features extensive navigation, multilingual support, and integrates with external services like Denyut reports and ALUN.
image: https://evoracircle.com/og/beranda.png
layout: provider
mcp_servers:
- description: Remote MCP server at alun.evoracircle.com requiring an API key.
  name: EVORA MCP Server
  slug: evoracircle-com-mcp-yml
modified: '2026-11-07'
name: EVORA
nav: Providers
network: true
overview: EVORA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Education, Decision-Making, and Indonesia.
random_paper: 11
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 9.5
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
  previous_composite: 14.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EVORA Domain Security
  slug: evoracircle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EVORA Vulnerability Disclosure
  slug: evoracircle-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: evoracircle-com
tags:
- Company
- Finance
- Education
- Decision-Making
- Indonesia
- Community
website: https://evoracircle.com/
---
