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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wix-provisioned Model Context Protocol endpoint served on the API Holdings corporate site and advertised in its llms.txt. It lets an agent read public site content and business details (search the sit
  name: API Holdings Site MCP
  slug: apiholdings-site-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/apiholdings/llms/apiholdings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apiholdings-llms.txt
- group: agent
  href: https://artifacts.apis.io/apiholdings/mcp/apiholdings-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apiholdings-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apiholdings/well-known/apiholdings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apiholdings-well-known.yml
- group: other
  href: https://artifacts.apis.io/apiholdings/hosts/apiholdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apiholdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/apiholdings/vendors/apiholdings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apiholdings-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apiholdings/security/apiholdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apiholdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apiholdings.in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apiholdings.in/_files/ugd/7760e6_48764f1e8dd44313be8091682bce631b.pdf
created: '2026-12-09'
description: API Holdings Limited (CIN U60100MH2019PLC323444, Navi Mumbai) is an Indian digital healthcare holding company that operates an integrated, end-to-end platform connecting consumers, pharmaceutical companies, wholesalers, pharmacies, hospitals, doctors, clinics and diagnostic labs. Its businesses and brands include PharmEasy (consumer medicine delivery and lab tests), Retailio (pharmacy-to-wholesaler distribution platform), Docon (clinic EMR and teleconsultation), Thyrocare (diagnostics) and Aknamed (hospital supplies procurement). The corporate site publishes no developer program; its only machine surface is the Wix-provisioned site MCP endpoint advertised in its llms.txt.
image: https://static.wixstatic.com/media/7760e6_bfc74b150fc940698a28b25cb8a650d2~mv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.apiholdings.in; 10 tools listed.
  name: API Holdings site MCP (Wix-provisioned)
  slug: api-holdings-site-mcp-wix-provisioned
modified: '2026-12-09'
name: API Holdings
nav: Providers
network: true
overview: API Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Pharmacy, and Diagnostics.
plans:
- name: API Holdings Plans Pricing
  plan_count: 0
  slug: apiholdings-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: API Holdings Rate Limits
  slug: apiholdings-rate-limits
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: API Holdings Domain Security
  slug: apiholdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apiholdings
tags:
- Company
- Healthcare
- Digital Health
- Pharmacy
- Diagnostics
- India
- Holding Company
- MCP
website: https://apiholdings.in
---
