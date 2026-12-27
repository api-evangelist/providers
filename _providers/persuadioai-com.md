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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://persuadioai.com/security
- group: agent
  href: https://artifacts.apis.io/persuadioai-com/mcp/persuadioai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/persuadioai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/persuadioai-com/well-known/persuadioai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/persuadioai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/persuadioai-com/hosts/persuadioai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/persuadioai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/persuadioai-com/vendors/persuadioai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/persuadioai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://persuadioai.com/terms
- group: auth
  title: ''
  type: Security
  url: https://persuadioai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://persuadioai.com/privacy
- group: start
  title: ''
  type: Login
  url: https://persuadioai.com/login
- group: auth
  href: https://artifacts.apis.io/persuadioai-com/security/persuadioai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/persuadioai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/persuadioai-com/security/persuadioai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/persuadioai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://persuadioai.com/
created: '2026-11-20'
description: PersuadioAI builds AI-driven follow‑up automation for real‑estate investors and agents. Their platform, named Sara, handles lead outreach via text, email and soon voice, keeping conversations moving until a human can step in. The team includes co‑founders Manny Fernandez (CEO), Santosh Gottipamula (CTO) and Harshavardhan Yaddalapuri (CPO), with backgrounds at CNBC, Forbes, Google and Cognizant. Based in San Francisco, PersuadioAI offers custom plans and integrates with existing CRMs to ensure no lead falls silent.
image: https://persuadioai.com/opengraph-image?ace5eaac75b36811
layout: provider
mcp_servers:
- description: Remote MCP server at api.persuadioai.com.
  name: PersuadioAI MCP Server
  slug: persuadioai-com-mcp-yml
modified: '2026-11-20'
name: PersuadioAI
nav: Providers
network: true
overview: PersuadioAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Real Estate, Lead Automation, Software-as-a-Service, and San Francisco.
random_paper: 18
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PersuadioAI Domain Security
  slug: persuadioai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PersuadioAI Trust Center
  slug: persuadioai-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: persuadioai-com
tags:
- Artificial Intelligence
- Real Estate
- Lead Automation
- Software-as-a-Service
- San Francisco
website: https://persuadioai.com/
---
