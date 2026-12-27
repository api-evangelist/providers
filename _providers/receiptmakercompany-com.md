---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Receipt Maker Company Agentic Access
  operation_count: 1
  slug: receiptmakercompany-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.receiptmakercompany.com/api/v1
  baseurl_source: declared
  description: The Phone Bill Taxes API from Receipt Maker Company, for phone bill taxes.
  name: Receipt Maker Company Phone Bill Taxes API
  slug: receiptmakercompany-com-phone-bill-taxes-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/receiptmakercompany-com/agentic-access/receiptmakercompany-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/receiptmakercompany-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/receiptmakercompany-com/rate-limits/receiptmakercompany-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/receiptmakercompany-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/receiptmakercompany-com/rules/receiptmakercompany-com-rules.yml
  title: ''
  type: Spectral
  url: rules/receiptmakercompany-com-rules.yml
- group: design
  href: https://artifacts.apis.io/receiptmakercompany-com/conformance/receiptmakercompany-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/receiptmakercompany-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/receiptmakercompany-com/llms/receiptmakercompany-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/receiptmakercompany-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/receiptmakercompany-com/mcp/receiptmakercompany-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/receiptmakercompany-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/receiptmakercompany-com/well-known/receiptmakercompany-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/receiptmakercompany-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/receiptmakercompany-com/hosts/receiptmakercompany-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/receiptmakercompany-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/receiptmakercompany-com/vendors/receiptmakercompany-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/receiptmakercompany-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.receiptmakercompany.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/receiptmakercompany
- group: auth
  href: https://artifacts.apis.io/receiptmakercompany-com/security/receiptmakercompany-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/receiptmakercompany-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://receiptmakercompany.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.receiptmakercompany.com/developers
created: '2026-12-06'
description: Receipt Maker Company provides a free JSON API that generates receipt images and calculates taxes for phone bills, groceries, diapers, period products, and alcohol across all 50 US states and Washington, DC. Users can retrieve receipt templates for major retailers such as Walmart, Target, KFC, and Burlington, and receive PNG or PDF outputs. The service requires no API key or sign‑up, offering open access to tax‑inclusive pricing data and customizable receipt generation for developers and businesses.
image: https://www.receiptmakercompany.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.receiptmakercompany.com.
  name: Receipt Maker Company MCP Server
  slug: receiptmakercompany-com-mcp-yml
modified: '2026-12-06'
name: Receipt Maker Company
nav: Providers
network: true
overview: 'Receipt Maker Company publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Phone Bill Taxes API. Tagged areas include Company, Tax, Receipts, and Free.


  The Receipt Maker Company catalog on APIs.io includes 1 Spectral governance ruleset.


  Receipt Maker Company''s developer surface includes documentation and 13 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 1
  name: Receipt Maker Company Rate Limits
  slug: receiptmakercompany-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Receipt Maker Company API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: receiptmakercompany-com-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 29.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Receipt Maker Company Domain Security
  slug: receiptmakercompany-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: receiptmakercompany-com
tags:
- Company
- Tax
- Receipts
- Free
website: https://receiptmakercompany.com
---
