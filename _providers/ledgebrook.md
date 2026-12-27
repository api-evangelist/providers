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
- group: auth
  href: https://artifacts.apis.io/ledgebrook/security/ledgebrook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgebrook-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ledgebrook/well-known/ledgebrook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledgebrook-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ledgebrook/llms/ledgebrook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledgebrook-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ledgebrook.com/
- group: other
  title: ''
  type: Products
  url: https://www.ledgebrook.com/products
- group: company
  title: ''
  type: About
  url: https://www.ledgebrook.com/about
- group: company
  title: ''
  type: Press
  url: https://www.ledgebrook.com/press
- group: operate
  title: ''
  type: Support
  url: https://www.ledgebrook.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.ledgebrook.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ledgebrook.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ledgebrook.com/privacy
- group: other
  title: ''
  type: Complaints
  url: https://www.ledgebrook.com/complaints
- group: other
  title: ''
  type: Claims
  url: https://www.ledgebrook.com/claims
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ledgebrook-insurance
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/ledgebrook_stock/
- group: commercial
  href: https://artifacts.apis.io/ledgebrook/terms/ledgebrook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ledgebrook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ledgebrook/privacy/ledgebrook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ledgebrook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ledgebrook/eligibility/ledgebrook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ledgebrook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ledgebrook/ai-preferences/ledgebrook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ledgebrook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ledgebrook/data-license/ledgebrook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ledgebrook-data-license.yml
created: '2026-08-01'
description: Ledgebrook is a technology-enabled excess and surplus (E&S) lines managing general agent (MGA) and reinsurance platform headquartered in Massachusetts and founded by Gage Caligaris. It underwrites specialty commercial casualty risk — general liability, professional liability, and cyber — exclusively through wholesale brokers, competing on quote speed rather than direct-to-consumer distribution. Its stack pairs a proprietary underwriting workbench with machine-learning models applied across submission intake, triage, data architecture, and pricing, backed by an engineering, data-science and product organization of 70+ people, with policy administration running on Socotra. Ledgebrook Re extends the business into delegated-authority reinsurance with London and Dubai operations. The company closed an oversubscribed Series C funding round in June 2025 and has appeared on the CB Insights 50 Most Innovative Insurtech Startups list. As of this profiling pass Ledgebrook publishes no
  public developer portal, API documentation, or machine-readable API contract — its broker quoting platform is a private, credentialed surface.
image: https://cdn.prod.website-files.com/63ebe9ba92c291dd8792fe4c/67ea881e9ab2f5f219dbe42a_ledgebrook-og.jpg
layout: provider
modified: '2026-08-01'
name: Ledgebrook
nav: Providers
network: true
overview: 'Ledgebrook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Excess and Surplus, and Specialty Insurance.


  Ledgebrook''s developer surface includes support and 19 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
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
screenshot: https://apis.io/screenshots/ledgebrook/ledgebrook-2026-08-07T171527.png
security:
- kind: domain-security
  name: Ledgebrook Domain Security
  slug: ledgebrook-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ledgebrook
tags:
- Company
- Insurance
- Insurtech
- Excess and Surplus
- Specialty Insurance
- Managing General Agent
- Reinsurance
- Commercial Liability
- Cyber Insurance
- Underwriting
website: https://www.ledgebrook.com/
---
