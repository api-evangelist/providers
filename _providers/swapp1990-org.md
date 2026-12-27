---
access_model:
  confidence: low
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
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/swapp1990-org/mcp/swapp1990-org-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/swapp1990-org-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swapp1990-org/llms/swapp1990-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swapp1990-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/swapp1990-org/well-known/swapp1990-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swapp1990-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/swapp1990-org/hosts/swapp1990-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swapp1990-org-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://swapp1990.org/ambience-maker/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swapp1990.org/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/swapp1990
- group: company
  title: ''
  type: Website
  url: https://swapp1990.org/
- group: auth
  href: https://artifacts.apis.io/swapp1990-org/security/swapp1990-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swapp1990-org-domain-security.yml
- group: other
  href: https://artifacts.apis.io/swapp1990-org/privacy/swapp1990-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swapp1990-org-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: All probed spec endpoints on discovered hosts returned HTML pages, not machine‑readable OpenAPI/AsyncAPI/GraphQL specifications.
  evidence:
  - status: 200
    url: https://cars.swapp1990.org/openapi.json
  - status: 404
    url: https://swapp1990.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Swapp1990-org is a placeholder company entry harvested from the MCP registry. Currently, no official website, API documentation, or developer portal has been identified for this entity. The profile remains a stub pending further discovery and verification of any publicly available resources or services associated with the organization.
image: https://assets.apievangelist.com/logo.png
layout: provider
modified: '2026-10-30'
name: swapp1990-org
nav: Providers
network: true
overview: 'swapp1990-org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Data, and Placeholder.


  swapp1990-org''s developer surface includes support and 9 more developer resources.'
plans:
- name: swapp1990-org Plans Pricing
  plan_count: 0
  slug: swapp1990-org-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: swapp1990-org Rate Limits
  slug: swapp1990-org-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swapp1990-org/swapp1990-org-2026-11-03T144136.png
security:
- kind: authentication
  name: swapp1990-org Authentication
  slug: swapp1990-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: swapp1990-org Domain Security
  slug: swapp1990-org-domain-security
  summary_line: TLSv1.3
slug: swapp1990-org
tags:
- Company
- Technology
- Data
- Placeholder
website: https://swapp1990.org/
---
