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
- group: company
  title: ''
  type: Blog
  url: https://tendo.com/healthcare-analytics/
- group: company
  title: ''
  type: BlogRSS
  url: https://tendo.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.tendo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tendo.com
- group: company
  title: ''
  type: Blog
  url: https://tendo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://tendo.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tendo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tendo.com/terms-of-use/#privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tendo-connects
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tendo.com
- group: design
  href: https://artifacts.apis.io/tendo/lifecycle/tendo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tendo-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/tendo/security/tendo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tendo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tendo/security/tendo-trust-center.yml
  title: ''
  type: Compliance
  url: security/tendo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tendo/security/tendo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tendo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tendo/terms/tendo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tendo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tendo/eligibility/tendo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tendo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tendo/data-license/tendo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tendo-data-license.yml
created: '2026-07-17'
description: Tendo is a healthcare software company founded in 2020 by siblings Dan and Jen Goldsmith (previously of Veeva Systems and Instructure) and headquartered in the Philadelphia area. Tendo builds a cloud, purpose-built healthcare platform and a suite of applications that connect patients, clinicians, providers, and caregivers across the care journey — spanning digital patient engagement, quality and clinical documentation improvement, hospital quality rankings analytics, and the Care Connect marketplace for employers, providers, and patients. The company raised a $50M Series B led by Lux Capital (with General Catalyst). Tendo runs public trust and status surfaces (a SafeBase trust center with SOC 2 and HIPAA, an Atlassian Statuspage) but does not publish a public developer portal or OpenAPI; API integration is delivered under private partner agreements. Surfaced as a Lux Capital portfolio company and enriched in the API Evangelist network.
image: https://tendo.com/wp-content/uploads/2023/02/tendo-logo-1200-675.png
layout: provider
modified: '2026-10-06'
name: Tendo
nav: Providers
network: true
overview: 'Tendo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Patient Engagement, and Care Coordination.


  Tendo''s developer surface includes engineering blog, documentation, support, and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tendo/tendo-2026-09-02T163049.png
security:
- kind: domain-security
  name: Tendo Domain Security
  slug: tendo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tendo Trust Center
  slug: tendo-trust-center
  summary_line: SOC 2, HIPAA
slug: tendo
tags:
- Company
- Healthcare
- Digital Health
- Patient Engagement
- Care Coordination
- Clinical Documentation
- Healthcare Analytics
- Software-as-a-Service
website: https://www.tendo.com
---
