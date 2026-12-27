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
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Multiplier provides technology services; the API is not publicly documented.
  name: Multiplier API
  slug: multiplier-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/multiplierholdings-com/mcp/multiplierholdings-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/multiplierholdings-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/multiplierholdings-com/well-known/multiplierholdings-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/multiplierholdings-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/multiplierholdings-com/hosts/multiplierholdings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/multiplierholdings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/multiplierholdings-com/vendors/multiplierholdings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/multiplierholdings-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.multiplierholdings.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/multiplierholdings-com/security/multiplierholdings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multiplierholdings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.multiplierholdings.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.multiplierholdings.com/terms
- group: commercial
  href: https://artifacts.apis.io/multiplierholdings-com/terms/multiplierholdings-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/multiplierholdings-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/multiplierholdings-com/privacy/multiplierholdings-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/multiplierholdings-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/multiplierholdings-com/eligibility/multiplierholdings-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/multiplierholdings-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/multiplierholdings-com/ai-preferences/multiplierholdings-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/multiplierholdings-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/multiplierholdings-com/data-license/multiplierholdings-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/multiplierholdings-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: API reference is gated behind a login on the MCP endpoint (app.multiplierholdings.com/mcp) returning 401.
  evidence:
  - status: 401
    url: https://app.multiplierholdings.com/mcp
  reason: partner-login
  state: gated
created: '2026-10-29'
description: 'Multiplier is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by lightspeed-venture-partners) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.prod.website-files.com/69de9c3fa0cf445a157431f1/6a0b3a7d7375144247492f4e_Multiplier-fulllogo-horizontal-green.svg
layout: provider
mcp_servers:
- description: Remote MCP server at app.multiplierholdings.com.
  name: Multiplier MCP Server
  slug: multiplierholdings-com-mcp-yml
modified: '2026-10-29'
name: Multiplier
nav: Providers
network: true
overview: Multiplier is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Professional Services, Technology, and Acquisition.
random_paper: 35
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/multiplierholdings-com/multiplierholdings-com-2026-11-03T135919.png
security:
- kind: authentication
  name: Multiplier Authentication
  slug: multiplierholdings-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Multiplier Domain Security
  slug: multiplierholdings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: multiplierholdings-com
tags:
- Company
- Artificial Intelligence
- Professional Services
- Technology
- Acquisition
website: https://www.multiplierholdings.com/
---
