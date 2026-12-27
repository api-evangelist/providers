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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sapiensolutions-com/plans/sapiensolutions-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sapiensolutions-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sapiensolutions-com/llms/sapiensolutions-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sapiensolutions-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sapiensolutions-com/mcp/sapiensolutions-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sapiensolutions-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sapiensolutions-com/well-known/sapiensolutions-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sapiensolutions-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sapiensolutions-com/hosts/sapiensolutions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sapiensolutions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sapiensolutions-com/vendors/sapiensolutions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sapiensolutions-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sapiensolutions.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sapiensolutions.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://sapiensolutions.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sapiensolutions
- group: auth
  href: https://artifacts.apis.io/sapiensolutions-com/security/sapiensolutions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapiensolutions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sapiensolutions.com/
coverage:
  checked: '2026-11-23'
  detail: No public machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on the provider's site.
  evidence:
  - status: 200
    url: https://sapiensolutions.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Sapien Solutions is a Cleveland‑based firm that provides AI‑enhanced automation, custom software, and IT infrastructure services. They help businesses reduce manual work, improve system integration, and maintain secure, reliable operations. Founded in 2026, the company offers policy and training, software integrations, and ongoing IT support, emphasizing human‑led oversight with AI tools where appropriate. Their services are tailored for small to mid‑size enterprises across Northeast Ohio and beyond, focusing on delivering measurable time and cost savings.
image: https://sapiensolutions.com/brand/share.png
layout: provider
mcp_servers:
- description: Remote MCP server at sapiensolutions.com.
  name: Sapien Solutions MCP Server
  slug: sapiensolutions-com-mcp-yml
modified: '2026-11-23'
name: Sapien Solutions
nav: Providers
network: true
overview: 'Sapien Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Software, IT, and Cleveland.


  Sapien Solutions'' developer surface includes pricing and 11 more developer resources.'
plans:
- name: Sapien Solutions Plans Pricing
  plan_count: 2
  slug: sapiensolutions-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 14.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 70.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sapien Solutions Domain Security
  slug: sapiensolutions-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sapiensolutions-com
tags:
- Artificial Intelligence
- Automation
- Software
- IT
- Cleveland
- Services
website: https://sapiensolutions.com/
---
