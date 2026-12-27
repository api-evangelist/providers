---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Parsyl offers custom API integration into the Parsyl Platform so customers and Data Partner Program vendors can push or pull shipment, sensor and condition data. Documentation is served from Parsyl''s '
  name: Parsyl Platform API
  slug: parsyl-platform-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/parsyl/security/parsyl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsyl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parsyl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parsyl.com/
- group: company
  title: ''
  type: Blog
  url: https://www.parsyl.com/media
- group: operate
  title: ''
  type: Support
  url: https://www.parsyl.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parsyl.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parsyl.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parsyl
- group: design
  href: https://artifacts.apis.io/parsyl/conformance/parsyl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parsyl-conformance.yml
- group: auth
  href: https://artifacts.apis.io/parsyl/conformance/parsyl-conformance.yml
  title: ''
  type: Compliance
  url: conformance/parsyl-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/parsyl/plans/parsyl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parsyl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parsyl/rate-limits/parsyl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parsyl-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/parsyl/llms/parsyl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsyl-llms.txt
- group: commercial
  href: https://artifacts.apis.io/parsyl/terms/parsyl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parsyl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parsyl/privacy/parsyl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parsyl-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/parsyl/data-license/parsyl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parsyl-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Parsyl's API reference lives on its own docs host, docs.parsyl.com, but every path there — including /openapi.json and /.well-known/* — 302s to /auth/login and into an Amazon Cognito user pool named parsyl-api-docs, so the contract is readable only by an authenticated Parsyl customer.
  evidence:
  - status: 302
    url: https://docs.parsyl.com/openapi.json
  - status: 302
    url: https://docs.parsyl.com/auth/login
  - status: 403
    url: https://api.parsyl.io/openapi.json
  - status: 404
    url: https://www.parsyl.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: Parsyl Inc. is a Denver, Colorado based technology-enabled cargo insurance company for perishable and temperature-sensitive supply chains, with an office in London and underwriting capacity placed at Lloyd's of London. It pairs IoT temperature and condition sensors with a data platform that turns shipment telemetry into risk insight, and sells that insight back as connected marine cargo insurance products — ColdCover cargo insurance, stock throughput, excess stock, legal liability, a small-business program, and the cargo market's first parametric spoilage policy. Customers include food, seafood, pharmaceutical, vaccine and semiconductor shippers, plus global health programs such as Africa CDC and PFSCM. Parsyl runs a Data Partner Program that ingests telemetry from third-party monitoring vendors (Berlinger, Copeland, Roambee, Sensitech, Tive) and offers custom API integration so customers can pull their own systems' data into the Parsyl Platform. The API surface is real but
  is documented only to authenticated customers at docs.parsyl.com; no OpenAPI, AsyncAPI, MCP server or agent card is published publicly.
image: https://www.parsyl.com/hubfs/favicon.ico
layout: provider
modified: '2026-08-26'
name: Parsyl
nav: Providers
network: true
overview: 'Parsyl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Cargo Insurance, Supply Chain, and Cold Chain.


  Parsyl''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
plans:
- name: Parsyl Plans Pricing
  plan_count: 0
  slug: parsyl-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Parsyl Rate Limits
  slug: parsyl-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parsyl/parsyl-2026-09-02T150909.png
security:
- kind: domain-security
  name: Parsyl Domain Security
  slug: parsyl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parsyl
tags:
- Company
- Insurance
- Cargo Insurance
- Supply Chain
- Cold Chain
- Logistics
- IoT
- Sensors
- Risk Management
- Food Safety
- Pharmaceuticals
- Global Health
website: https://www.parsyl.com/
---
