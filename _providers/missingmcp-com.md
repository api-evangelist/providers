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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/missingmcp-com/llms/missingmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/missingmcp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/missingmcp-com/well-known/missingmcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/missingmcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/missingmcp-com/hosts/missingmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/missingmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/missingmcp-com/vendors/missingmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/missingmcp-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://missingmcp.com/privacy
- group: auth
  href: https://artifacts.apis.io/missingmcp-com/security/missingmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/missingmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://missingmcp.com/
- group: other
  href: https://artifacts.apis.io/missingmcp-com/privacy/missingmcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/missingmcp-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://missingmcp.com/
  reason: no-developer-program
  state: none
created: '2026-10-30'
description: 'missingmcp-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://missingmcp.com/static/og.png?v=7af9d31e
layout: provider
modified: '2026-10-30'
name: missingmcp-com
nav: Providers
network: true
overview: missingmcp-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Connectors, Health Data, OAuth, and Open Source.
random_paper: 6
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/missingmcp-com/missingmcp-com-2026-11-03T135659.png
security:
- kind: domain-security
  name: missingmcp-com Domain Security
  slug: missingmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: missingmcp-com
tags:
- AI Connectors
- Health Data
- OAuth
- Open Source
website: https://missingmcp.com/
---
