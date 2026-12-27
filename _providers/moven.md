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
- group: company
  title: ''
  type: Website
  url: https://www.moven.com/
- group: company
  title: ''
  type: About
  url: https://moven.com/who-we-are/index.html
- group: company
  title: ''
  type: Partners
  url: https://moven.com/partners/index.html
- group: operate
  title: ''
  type: Support
  url: https://moven.com/contact-us/index.html
- group: auth
  href: https://artifacts.apis.io/moven/security/moven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moven-domain-security.yml
created: '2026-07-17'
description: Moven (Movencorp Newco Inc.) is a New York City fintech founded in 2011 by Brett King and Alex Sion. Originally a direct-to-consumer mobile banking and financial-wellness app, the company pivoted in 2020 to a business-to-business model, licensing its spending-analytics and financial-wellness technology to banks, credit unions, and other fintechs through open APIs and SDKs. Its data-driven engagement modules power companion and challenger-bank experiences such as TD Bank's MySpend and Westpac's CashNav. Moven's API and SDK surface is partner-gated behind a demo/sandbox request rather than a self-serve public developer portal, so no public OpenAPI, reference documentation, or GitHub organization is available for catalog harvesting.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moven.png
layout: provider
modified: '2026-07-20'
name: Moven
nav: Providers
network: true
overview: 'Moven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Financial Services, and Digital Banking.


  Moven''s developer surface includes support and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.4
      score: 0.9
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moven/moven-2026-08-07T184353.png
security:
- kind: domain-security
  name: Moven Domain Security
  slug: moven-domain-security
  summary_line: TLSv1.3
slug: moven
tags:
- Company
- Fintech
- Banking
- Financial Services
- Digital Banking
- Financial Wellness
- Banking as a Service
- SDK
- Analytics
website: https://www.moven.com/
---
