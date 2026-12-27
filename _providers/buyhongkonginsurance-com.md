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
- group: agent
  href: https://artifacts.apis.io/buyhongkonginsurance-com/llms/buyhongkonginsurance-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buyhongkonginsurance-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/buyhongkonginsurance-com/mcp/buyhongkonginsurance-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buyhongkonginsurance-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/buyhongkonginsurance-com/hosts/buyhongkonginsurance-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buyhongkonginsurance-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/buyhongkonginsurance-com/vendors/buyhongkonginsurance-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buyhongkonginsurance-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://buyhongkonginsurance.com/trust/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buyhongkonginsurance.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://buyhongkonginsurance.com/guides/
- group: auth
  href: https://artifacts.apis.io/buyhongkonginsurance-com/security/buyhongkonginsurance-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buyhongkonginsurance-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buyhongkonginsurance.com/
- group: other
  href: https://artifacts.apis.io/buyhongkonginsurance-com/privacy/buyhongkonginsurance-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buyhongkonginsurance-com-privacy-policy.yml
coverage:
  checked: '2026-11-03'
  detail: The website provides only consumer information and no developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://buyhongkonginsurance.com
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: Hong Kong Insurance Connect provides a comparative platform for Hong Kong insurance plans, covering savings, critical illness, VHIS, and fulfillment ratios. It aggregates public sources and offers information-only licensed broker referrals, enabling users to explore plan cover, exclusions, and insurer sources, and request broker introductions.
image: https://buyhongkonginsurance.com/icons/logo-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at buyhongkonginsurance.com.
  name: Hong Kong Insurance Connect MCP Server
  slug: buyhongkonginsurance-com-mcp-yml
modified: '2026-11-03'
name: Hong Kong Insurance Connect
nav: Providers
network: true
overview: 'Hong Kong Insurance Connect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Hong Kong, Comparison, Brokerage, and Finance.


  Hong Kong Insurance Connect''s developer surface includes documentation and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 16.6
      score: 9.5
      weight: 0.15
    base: 11.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hong Kong Insurance Connect Domain Security
  slug: buyhongkonginsurance-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buyhongkonginsurance-com
tags:
- Insurance
- Hong Kong
- Comparison
- Brokerage
- Finance
website: https://buyhongkonginsurance.com/
---
