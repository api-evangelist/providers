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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/petsmart/security/petsmart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/petsmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/petsmart/security/petsmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petsmart-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/petsmart
- group: company
  title: ''
  type: Website
  url: https://www.petsmart.com
- group: company
  title: ''
  type: About
  url: https://www.petsmart.com/help/about-petsmart-A0029.html
- group: company
  title: ''
  type: Careers
  url: https://careers.petsmart.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.petsmart.com/help/terms-and-conditions-A0021.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.petsmart.com/help/privacy-policy-A0020.html
created: '2026-04-28'
description: PetSmart is a North American chain of retail stores selling specialty pet supplies, services, and small companion animals. This repository tracks any publicly available APIs, SDKs, and developer resources for PetSmart.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/petsmart.png
layout: provider
modified: '2026-04-28'
name: PetSmart
nav: Providers
network: true
overview: PetSmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Pets, and Fortune 1000.
press:
- date: ''
  title: 'Paws and profits: PetSmart announces new executive vice ...'
  url: https://www.dvm360.com/view/paws-and-profits-petsmart-announces-new-executive-vice-president-and-more
- date: ''
  title: Petlibro Expands Access to AI-Powered Luma Smart Litter ...
  url: https://www.prnewswire.com/news-releases/petlibro-expands-access-to-ai-powered-luma-smart-litter-box-with-petsmart-launch-302715600.html
- date: ''
  title: How PetSmart is using AI in its revamped loyalty program
  url: https://www.modernretail.co/marketing/how-petsmart-is-using-ai-in-its-revamped-loyalty-program/
- date: ''
  title: Boosting Customer Engagement and Loyalty With AI ...
  url: https://www.databricks.com/customers/petsmart/ai
- date: ''
  title: PetSmart Charities and Deutsch LA Support Crowded ...
  url: https://petsmartcharities.org/press-releases/petsmart-charities-and-deutsch-la-support-crowded-shelters-with-ai-tool-rescue-writer-ahead-of-national-adoption-week-nov-6-12
random_paper: 0
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 5.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/petsmart/petsmart-2026-06-20T191627.png
security:
- kind: domain-security
  name: PetSmart Domain Security
  slug: petsmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PetSmart Vulnerability Disclosure
  slug: petsmart-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: petsmart
tags:
- Retail
- Pets
- Fortune 1000
website: https://www.petsmart.com
---
