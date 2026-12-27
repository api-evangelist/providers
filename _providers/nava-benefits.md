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
  href: https://artifacts.apis.io/nava-benefits/security/nava-benefits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nava-benefits-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nava-benefits/llms/nava-benefits-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nava-benefits-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.navabenefits.com
- group: company
  title: ''
  type: Blog
  url: https://www.navabenefits.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navabenefits.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.navabenefits.com/website-terms-of-service
- group: commercial
  href: https://artifacts.apis.io/nava-benefits/terms/nava-benefits-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nava-benefits-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nava-benefits/privacy/nava-benefits-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nava-benefits-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nava-benefits/eligibility/nava-benefits-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nava-benefits-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nava-benefits/ai-preferences/nava-benefits-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nava-benefits-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nava-benefits/data-license/nava-benefits-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nava-benefits-data-license.yml
created: '2026-07-17'
description: Nava Benefits is a modern employee benefits brokerage that pairs expert human advisors with AI-driven technology to help HR teams manage health insurance renewals, audit billing, control benefits costs, and improve the employee experience. Its platform includes "HQ for HR" for benefits administration, renewals, and document management, and "HQ for Employees" for 24/7 benefits support, plan-decision tools, provider search, and digital ID cards, backed by consultants advising on self-funding and captive strategies. Surfaced as a gv portfolio company and added to the API Evangelist network; this enrichment pass found no public API, developer portal, or developer documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nava-benefits.png
layout: provider
modified: '2026-07-20'
name: Nava Benefits
nav: Providers
network: true
overview: 'Nava Benefits is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Employee Benefits, Health Insurance, and Insurance.


  Nava Benefits'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nava-benefits/nava-benefits-2026-08-07T184718.png
security:
- kind: domain-security
  name: Nava Benefits Domain Security
  slug: nava-benefits-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nava-benefits
tags:
- Company
- Enterprise
- Employee Benefits
- Health Insurance
- Insurance
- Benefits Administration
- Insurtech
- HR Technology
website: https://www.navabenefits.com
---
