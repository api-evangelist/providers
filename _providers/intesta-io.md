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
  score: 2.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Intesta provides a developer portal for integrating its services.
  name: Intesta API
  slug: intesta-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/intesta-io/mcp/intesta-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intesta-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/intesta-io/well-known/intesta-io-raposa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intesta-io-raposa-security.txt
- group: auth
  href: https://artifacts.apis.io/intesta-io/well-known/intesta-io-mining-scan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intesta-io-mining-scan-security.txt
- group: auth
  href: https://artifacts.apis.io/intesta-io/well-known/intesta-io-dcescrypt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intesta-io-dcescrypt-security.txt
- group: auth
  href: https://artifacts.apis.io/intesta-io/well-known/intesta-io-darkpanther-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intesta-io-darkpanther-security.txt
- group: agent
  href: https://artifacts.apis.io/intesta-io/well-known/intesta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intesta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/intesta-io/hosts/intesta-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intesta-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intesta.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intesta.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://intesta.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://intesta.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://intesta.io/developers
- group: auth
  href: https://artifacts.apis.io/intesta-io/security/intesta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intesta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intesta.io/
- group: commercial
  href: https://artifacts.apis.io/intesta-io/terms/intesta-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intesta-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intesta-io/privacy/intesta-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intesta-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intesta-io/eligibility/intesta-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intesta-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/intesta-io/ai-preferences/intesta-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/intesta-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/intesta-io/data-license/intesta-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intesta-io-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec could be retrieved; attempts to fetch typical spec URLs timed out or failed.
  evidence:
  - status: timeout
    url: https://intesta.io/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: 'intesta-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at intesta.io.
  name: intesta-io MCP Server
  slug: intesta-io-mcp-yml
modified: '2026-10-30'
name: intesta-io
nav: Providers
network: true
overview: 'intesta-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  intesta-io''s developer surface includes pricing, documentation, and 17 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 56.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intesta-io/intesta-io-2026-11-03T133946.png
security:
- kind: domain-security
  name: intesta-io Domain Security
  slug: intesta-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intesta-io
tags:
- Company
website: https://intesta.io/
---
