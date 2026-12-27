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
  href: https://artifacts.apis.io/honeycomb-insurance-services/llms/honeycomb-insurance-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeycomb-insurance-services-llms.txt
- group: other
  href: https://artifacts.apis.io/honeycomb-insurance-services/hosts/honeycomb-insurance-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeycomb-insurance-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/honeycomb-insurance-services/vendors/honeycomb-insurance-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeycomb-insurance-services-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honeycombinsurance.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honeycombinsurance.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://honeycombinsurance.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/honeycomb-insurance-services/security/honeycomb-insurance-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeycomb-insurance-services-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honeycombinsurance.com/
coverage:
  checked: '2026-12-04'
  detail: No public API spec found; openapi.json returns 404.
  evidence:
  - status: 404
    url: https://honeycombinsurance.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: Honeycomb Insurance provides real estate insurance products, including landlord, condo association (COA), and homeowner association (HOA) coverage. It serves condo and homeowner associations, building owners, property managers, and developers with digital quoting, customizable policies, and online access to documents. The company operates as a general agent for affiliated insurers and is licensed as a property and casualty insurance agency in all states where its products are offered.
image: https://cdn.prod.website-files.com/68aff9ff6305c441763ba5bc/699d9461fdf1b53445042e7e_footer-cta_zdo472%20(1).webp
layout: provider
modified: '2026-12-03'
name: Honeycomb Insurance Services
nav: Providers
network: true
overview: Honeycomb Insurance Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Real Estate Insurance, Landlord Insurance, Condo Association, and Homeowner Association.
random_paper: 10
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honeycomb-insurance-services/honeycomb-insurance-services-2026-12-08T214941.png
security:
- kind: domain-security
  name: Honeycomb Insurance Services Domain Security
  slug: honeycomb-insurance-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honeycomb-insurance-services
tags:
- Insurance
- Real Estate Insurance
- Landlord Insurance
- Condo Association
- Homeowner Association
- Developers
website: https://honeycombinsurance.com/
---
