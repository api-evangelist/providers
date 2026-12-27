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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/healthjoy/security/healthjoy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthjoy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthjoy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.healthjoy.com/resources
- group: operate
  title: ''
  type: Support
  url: https://healthjoymemberservices.zendesk.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://www.healthjoy.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthjoy.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthjoy.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/healthjoy
- group: auth
  title: ''
  type: Compliance
  url: https://www.healthjoy.com/privacy-security
- group: agent
  href: https://artifacts.apis.io/healthjoy/llms/healthjoy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthjoy-llms.txt
- group: build
  href: https://artifacts.apis.io/healthjoy/packages/healthjoy-packages.yml
  title: ''
  type: Packages
  url: packages/healthjoy-packages.yml
- group: design
  href: https://artifacts.apis.io/healthjoy/conformance/healthjoy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthjoy-conformance.yml
- group: other
  title: Forge Global listing
  type: SecondaryMarket
  url: https://forgeglobal.com/healthjoy_stock/
- group: commercial
  href: https://artifacts.apis.io/healthjoy/terms/healthjoy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/healthjoy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/healthjoy/privacy/healthjoy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/healthjoy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/healthjoy/compliance/healthjoy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/healthjoy-compliance.yml
- group: other
  href: https://artifacts.apis.io/healthjoy/eligibility/healthjoy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/healthjoy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/healthjoy/ai-preferences/healthjoy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/healthjoy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/healthjoy/data-license/healthjoy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/healthjoy-data-license.yml
created: '2026-08-04'
description: HealthJoy is a Chicago-based employee-benefits engagement, healthcare navigation, and cost-containment platform founded in 2014, which markets itself as a "Benefits Operating System" (BOS) for employers and benefit consultants. It unifies fragmented health benefits into a single member-facing app combining Joy AI — a 24/7 AI assistant trained on each client's benefits plan — with a licensed human healthcare concierge team, provider search with cost scores and quality ratings, prescription savings, medical bill review, and an intelligent steerage engine that routes members to high-value, fair-priced care. Employers and consultants get a client dashboard reporting engagement, utilization, savings, and ROI. HealthJoy reports 1,800+ client companies and 1.25M+ members. It publishes no public developer API, developer portal, or machine-readable API contract; integrations with benefits-administration and TPA vendors (e.g. Employee Navigator) are delivered as managed eligibility/census
  data feeds set up by its implementation team rather than as a self-serve API.
image: https://framerusercontent.com/images/V67oySpbzNWmW6h5NeKzMj7v8.png
layout: provider
modified: '2026-08-04'
name: HealthJoy
nav: Providers
network: true
overview: 'HealthJoy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Employee Benefits, and Benefits Administration.


  HealthJoy''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 16.6
      score: 16.9
      weight: 0.15
    base: 20.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthjoy/healthjoy-2026-08-07T170219.png
security:
- kind: domain-security
  name: HealthJoy Domain Security
  slug: healthjoy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healthjoy
tags:
- Company
- Health
- Healthcare
- Employee Benefits
- Benefits Administration
- Health Insurance
- Healthcare Navigation
- Human Resources
- Insurance
- Artificial Intelligence
- HIPAA
- Cost Containment
website: https://www.healthjoy.com/
---
