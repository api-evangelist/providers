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
- description: API reference for EspoCRM, providing CRUD operations for CRM entities.
  name: EspoCRM API
  slug: espocrm-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.espocrm.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.espocrm.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.espocrm.com/plans/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.espocrm.com/extensions/sales-pack/release-notes/
- group: auth
  href: https://artifacts.apis.io/espocrm/security/espocrm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/espocrm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.espocrm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.espocrm.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.espocrm.com/espocrm-api/
- group: operate
  title: ''
  type: Support
  url: https://www.espocrm.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.espocrm.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.espocrm.com/tos/
- group: commercial
  href: https://artifacts.apis.io/espocrm/terms/espocrm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/espocrm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/espocrm/privacy/espocrm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/espocrm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/espocrm/eligibility/espocrm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/espocrm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/espocrm/ai-preferences/espocrm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/espocrm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/espocrm/data-license/espocrm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/espocrm-data-license.yml
coverage:
  checked: '2026-09-21'
  detail: Documentation is publicly available but no OpenAPI or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://docs.espocrm.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-21'
description: EspoCRM is an open-source Customer Relationship Management (CRM) platform that enables businesses to manage their sales, marketing, and customer support processes. It offers a flexible, customizable solution with features such as lead management, opportunity tracking, activity streams, and integration capabilities. EspoCRM provides a modern web interface, role-based access control, and extensible architecture through extensions and API access, allowing developers to build custom workflows and integrate with external services. The platform is designed for small to medium-sized enterprises seeking a cost-effective, self-hosted CRM solution.
image: http://www.espocrm.com/images/free-crm-social.jpg
layout: provider
modified: '2026-10-06'
name: EspoCRM
nav: Providers
network: true
overview: 'EspoCRM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Open Source, Sales, and Marketing.


  EspoCRM''s developer surface includes pricing, changelog, documentation, API reference, support, engineering blog, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 19.6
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
screenshot: https://apis.io/screenshots/espocrm/espocrm-2026-10-11T104301.png
security:
- kind: domain-security
  name: EspoCRM Domain Security
  slug: espocrm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: espocrm
tags:
- Company
- CRM
- Open Source
- Sales
- Marketing
website: https://www.espocrm.com/
---
