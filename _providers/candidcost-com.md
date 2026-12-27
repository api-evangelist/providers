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
api_count: 1
apis:
- description: CandidCost provides cost estimation APIs.
  name: CandidCost API
  slug: candidcost-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/candidcost-com/llms/candidcost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candidcost-com-llms.txt
- group: other
  href: https://artifacts.apis.io/candidcost-com/hosts/candidcost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/candidcost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/candidcost-com/vendors/candidcost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/candidcost-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://candidcost.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://candidcost.com/privacy
- group: auth
  href: https://artifacts.apis.io/candidcost-com/security/candidcost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candidcost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://candidcost.com/
- group: commercial
  href: https://artifacts.apis.io/candidcost-com/terms/candidcost-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/candidcost-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/candidcost-com/privacy/candidcost-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/candidcost-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/candidcost-com/data-license/candidcost-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/candidcost-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing documented API endpoints.
  evidence:
  - status: 200
    url: https://candidcost.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: CandidCost provides free homebuying tools built on public U.S. government data, offering transparent cost calculations, fee fairness checks, and qualification assistance. All numbers are sourced, no lender referrals, and user information is never sold. The service is owned by Vaspera Capital, an AI product studio.
layout: provider
modified: '2026-11-04'
name: CandidCost
nav: Providers
network: true
overview: CandidCost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Home Buying, Real Estate, Finance, Data, and Transparency.
random_paper: 16
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CandidCost Domain Security
  slug: candidcost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: candidcost-com
tags:
- Home Buying
- Real Estate
- Finance
- Data
- Transparency
website: https://candidcost.com/
---
