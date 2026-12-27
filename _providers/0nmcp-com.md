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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API referenced by the provider's website, but no public machine‑readable specification is available.
  name: 0nMCP API
  slug: 0nmcp-api
artifact_total: 4
common:
- group: operate
  title: ''
  type: Support
  url: https://www.0nmcp.com/forum/c/help
- group: agent
  href: https://artifacts.apis.io/0nmcp-com/llms/0nmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/0nmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/0nmcp-com/well-known/0nmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/0nmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/0nmcp-com/hosts/0nmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/0nmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/0nmcp-com/vendors/0nmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/0nmcp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/0nmcp-com/packages/0nmcp-com-packages.yml
  title: ''
  type: SDKs
  url: packages/0nmcp-com-packages.yml
- group: build
  href: https://artifacts.apis.io/0nmcp-com/packages/0nmcp-com-packages.yml
  title: ''
  type: Packages
  url: packages/0nmcp-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.0nmcp.com/glossary/webhook
- group: auth
  title: ''
  type: Security
  url: https://www.0nmcp.com/security
- group: start
  title: ''
  type: Login
  url: https://www.0nmcp.com/login
- group: auth
  href: https://artifacts.apis.io/0nmcp-com/security/0nmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/0nmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.0nmcp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.0nmcp.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/0nork
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.0nmcp.com/privacy
- group: other
  href: https://artifacts.apis.io/0nmcp-com/privacy/0nmcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/0nmcp-com-privacy-policy.yml
coverage:
  checked: '2026-10-31'
  detail: The provider's website is a JavaScript-rendered SPA with no machine‑readable API documentation or spec links.
  evidence:
  - status: 200
    url: https://www.0nmcp.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: 'The white-label AI engine behind the agency stack — an agency copilot, a US-based agency CRM and client portals on one connection to 1,630 tools across 97 services. White-label AI infrastructure for marketing agencies: an agency copilot, a US-based agency CRM, client portals, and consulting to finish stalled or half-built applications under the agency own brand.'
image: https://www.0nmcp.com/brand/0nmcp-logo-white.svg
layout: provider
modified: '2026-10-31'
name: 0nMCP
nav: Providers
network: true
overview: '0nMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, White Label, Agency, CRM, and Integration.


  0nMCP''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 0
  name: 0nMCP Rate Limits
  slug: 0nmcp-com-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 16.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/0nmcp-com/0nmcp-com-2026-12-08T090355.png
security:
- kind: authentication
  name: 0nMCP Authentication
  slug: 0nmcp-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: 0nMCP Domain Security
  slug: 0nmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 0nmcp-com
tags:
- Artificial Intelligence
- White Label
- Agency
- CRM
- Integration
- Marketing
website: https://www.0nmcp.com/
---
