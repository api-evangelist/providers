---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Provides REST endpoints for accessing US insurance agent and adjuster contact data as described in the CSV documentation.
  name: Insurance Agents Data API
  slug: insurance-agents-data-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/insuranceagentsdata-com/plans/insuranceagentsdata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/insuranceagentsdata-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/insuranceagentsdata-com/llms/insuranceagentsdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insuranceagentsdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/insuranceagentsdata-com/hosts/insuranceagentsdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insuranceagentsdata-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/insuranceagentsdata-com/security/insuranceagentsdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insuranceagentsdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insuranceagentsdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://insuranceagentsdata.com/agent-api
- group: commercial
  title: ''
  type: Pricing
  url: https://insuranceagentsdata.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://insuranceagentsdata.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insuranceagentsdata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insuranceagentsdata.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://insuranceagentsdata.com/agent-api
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://insuranceagentsdata.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Insurance Agents Data provides a REST API offering access to a comprehensive US insurance agent and adjuster contact database. The service includes over 1.8 million agent records and 300,000 adjuster records, with details such as names, emails, phone numbers, and licensing information. Customers can purchase state-specific or nationwide data packs in CSV format, and a free sample of 1,000 rows is available for evaluation. The platform emphasizes data quality and compliance, offering pricing tiers and a clear privacy policy.
image: https://insuranceagentsdata.com/opengraph-image
layout: provider
modified: '2026-12-05'
name: Insurance Agents Data
nav: Providers
network: true
overview: 'Insurance Agents Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Data, Contact Lists, and US.


  Insurance Agents Data''s developer surface includes documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Insurance Agents Data Plans Pricing
  plan_count: 5
  slug: insuranceagentsdata-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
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
screenshot: https://apis.io/screenshots/insuranceagentsdata-com/insuranceagentsdata-com-2026-12-08T220828.png
security:
- kind: domain-security
  name: Insurance Agents Data Domain Security
  slug: insuranceagentsdata-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insuranceagentsdata-com
tags:
- Insurance
- Data
- Contact Lists
- US
website: https://insuranceagentsdata.com
---
