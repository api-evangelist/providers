---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/vytalize-health/security/vytalize-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vytalize-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vytalizehealth.com/
- group: start
  title: ''
  type: Login
  url: https://app.vytalizehealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.vytalizehealth.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.vytalizehealth.com/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vytalizehealth.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vytalizehealth
- group: agent
  href: https://artifacts.apis.io/vytalize-health/llms/vytalize-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vytalize-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vytalize-health/plans/vytalize-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vytalize-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vytalize-health/rate-limits/vytalize-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vytalize-health-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/vytalize-health/privacy/vytalize-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vytalize-health-privacy-policy.yml
coverage:
  checked: '2026-09-04'
  detail: Vytalize Health ships software only to signed-on practice partners through an Entra ID login at app.vytalizehealth.com; the product backend that portal calls (prod-banzai-services.vytalizehealth.com, an AWS ELB) drops public TCP connections on 443 on every published address, and the company's only openly reachable machine-readable API is the marketing site's WordPress REST index at www.vytalizehealth.com/wp-json/, which is CMS infrastructure and not a Vytalize product.
  evidence:
  - status: 0
    url: https://prod-banzai-services.vytalizehealth.com/
  - status: 200
    url: https://www.vytalizehealth.com/page-sitemap.xml
  - status: 404
    url: https://www.vytalizehealth.com/.well-known/api-catalog
  - status: 404
    url: https://www.vytalizehealth.com/openapi.json
  - status: 404
    url: https://app.vytalizehealth.com/.well-known/agent-card.json
  - status: 200
    url: https://www.vytalizehealth.com/wp-json/
  reason: no-developer-program
  state: none
created: '2026-09-04'
description: 'Vytalize Health is a Hoboken, New Jersey based value-based care company that operates as a Medicare Accountable Care Organization (ACO), partnering with independent primary care practices, group practices, community health centers and existing ACOs to move them into risk-bearing Medicare programs. The company pairs shared-savings economics with a technology and clinical services stack: Vytal Insights, a physician-built clinical decision support product that analyzes claims data, clinical notes, hospital admission-discharge-transfer feeds and social determinants of health to surface point-of-care recommendations; Vytal Care, a suite of remote and in-home programs (transitions of care, chronic disease management, home health review) delivered by an interdisciplinary team of RN care managers, health coaches, pharmacists and licensed clinical social workers; and Vytal Network, its specialist, hospital and ancillary provider network layer. Vytalize supports tens of thousands of
  Medicare beneficiaries across multiple states. Its software reaches practice partners through an authenticated web portal at app.vytalizehealth.com rather than through a public developer platform.'
image: https://www.vytalizehealth.com/wp-content/uploads/2018/10/vytalizelogofooter.png
layout: provider
modified: '2026-09-04'
name: Vytalize Health
nav: Providers
network: true
overview: 'Vytalize Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Value-Based Care, Accountable Care Organization, and Medicare.


  Vytalize Health''s developer surface includes support, engineering blog, and 9 more developer resources.'
plans:
- name: Vytalize Health Plans Pricing
  plan_count: 0
  slug: vytalize-health-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Vytalize Health Rate Limits
  slug: vytalize-health-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vytalize-health/vytalize-health-2026-10-11T133230.png
security:
- kind: authentication
  name: Vytalize Health Authentication
  slug: vytalize-health-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Vytalize Health Domain Security
  slug: vytalize-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vytalize-health
tags:
- Company
- Healthcare
- Value-Based Care
- Accountable Care Organization
- Medicare
- Population Health
- Clinical Decision Support
- Care Management
- Health Data
website: https://www.vytalizehealth.com/
---
