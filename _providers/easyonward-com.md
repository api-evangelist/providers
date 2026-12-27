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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/easyonward-com/llms/easyonward-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyonward-com-llms.txt
- group: other
  href: https://artifacts.apis.io/easyonward-com/hosts/easyonward-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easyonward-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/easyonward-com/vendors/easyonward-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/easyonward-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easyonward.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easyonward.com/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://easyonward.com/guides/freedom-of-movement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EasyOnward
- group: auth
  href: https://artifacts.apis.io/easyonward-com/security/easyonward-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyonward-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easyonward.com/
coverage:
  checked: '2026-11-06'
  detail: Provider documentation is markdown without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://easyonward.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Travel risk intelligence – passport, visa, transit, and baggage analysis for every itinerary. EasyOnward provides comprehensive travel risk assessments, helping travelers and businesses understand visa requirements, transit restrictions, and baggage allowances across global destinations. The platform offers real-time updates and detailed insights to ensure safe and compliant journeys.
image: https://easyonward.com/opengraph-image?ca2c145e8c4b203e
layout: provider
modified: '2026-11-06'
name: EasyOnward
nav: Providers
network: true
overview: 'EasyOnward is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Risk Management, Intelligence, Visa, and baggage.


  EasyOnward''s developer surface includes documentation and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EasyOnward Domain Security
  slug: easyonward-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: easyonward-com
tags:
- Travel
- Risk Management
- Intelligence
- Visa
- baggage
website: https://easyonward.com/
---
