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
- description: Evolize provides accessibility assessment and monitoring APIs as described in their public documentation.
  name: Evolize API
  slug: evolize-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/evolize-com/plans/evolize-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evolize-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/evolize-com/llms/evolize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evolize-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/evolize-com/mcp/evolize-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evolize-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/evolize-com/hosts/evolize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evolize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evolize-com/vendors/evolize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evolize-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://evolize.com/security
- group: start
  title: ''
  type: Login
  url: https://evolize.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://evolize.com/accessibility/guides/homepage-accessibility-scan
- group: auth
  href: https://artifacts.apis.io/evolize-com/security/evolize-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evolize-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/evolize-com/security/evolize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evolize.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://evolize.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evolize.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evolize.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://evolize.com/company
- group: agent
  title: ''
  type: MCP
  url: https://evolize.com/mcp
coverage:
  checked: '2026-11-07'
  detail: Public documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://evolize.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Evolize provides a digital risk intelligence platform that offers free website accessibility assessments, detects technical and operational signals, and delivers remediation guidance without requiring an account. It monitors sites for changes, helping organizations prevent litigation and improve accessibility compliance.
image: https://evolize.com/social/evolize-og-default-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at evolize.com.
  name: Evolize MCP Server
  slug: evolize-com-mcp-yml
modified: '2026-11-07'
name: Evolize
nav: Providers
network: true
overview: 'Evolize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accessibility, Risk Intelligence, Digital, and Platform.


  Evolize''s developer surface includes documentation, pricing, support, and 13 more developer resources.'
plans:
- name: Evolize Plans Pricing
  plan_count: 3
  slug: evolize-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 23.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evolize Domain Security
  slug: evolize-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Evolize Vulnerability Disclosure
  slug: evolize-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: evolize-com
tags:
- Company
- Accessibility
- Risk Intelligence
- Digital
- Platform
website: https://evolize.com/
---
