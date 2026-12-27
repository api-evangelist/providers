---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/accompany-health/plans/accompany-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accompany-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accompany-health/rate-limits/accompany-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accompany-health-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.accompanyhealth.com
- group: auth
  href: https://artifacts.apis.io/accompany-health/security/accompany-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accompany-health-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://accompanyhealth.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://accompanyhealth.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://accompanyhealth.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://accompanyhealth.com/notice-of-privacy-practices/
- group: company
  title: ''
  type: BlogRSS
  url: https://accompanyhealth.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Accompany-Health
- group: agent
  href: https://artifacts.apis.io/accompany-health/llms/accompany-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accompany-health-llms.txt
- group: design
  href: https://artifacts.apis.io/accompany-health/conformance/accompany-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accompany-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/accompany-health/privacy/accompany-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accompany-health-privacy-policy.yml
coverage:
  checked: '2026-08-15'
  detail: Accompany Health is a value-based care-delivery organization, not a software vendor — its entire public surface is a 27-page WordPress marketing site whose "For Providers" page routes referring clinicians to a web contact form rather than to any partner API, and the only machine-readable HTTP surface on the domain is the default WordPress core REST API at /wp-json/, which is CMS infrastructure WordPress ships with every install and not an API this company designed, documents or supports.
  evidence:
  - status: 404
    url: https://accompanyhealth.com/openapi.json
  - status: 404
    url: https://accompanyhealth.com/.well-known/agent-card.json
  - status: 404
    url: https://accompanyhealth.com/.well-known/security.txt
  - status: 404
    url: https://accompanyhealth.com/graphql
  - status: 200
    url: https://accompanyhealth.com/page-sitemap.xml
  - status: 200
    url: https://accompanyhealth.com/wp-json/
  - status: 200
    url: https://github.com/Accompany-Health
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Accompany Health is a value-based healthcare company that delivers integrated in-home and virtual care to patients with complex, chronic conditions, primarily those covered by Medicaid and Medicare. Its multidisciplinary care teams combine primary care, behavioral health, and social care, wrapping medical treatment with support for the social drivers of health. The company operates in Massachusetts, Michigan (Detroit), and Colorado (Denver), works with health plans and providers, and is HIPAA compliant. It was surfaced as a portfolio company of IVP and profiled in the API Evangelist network; it publishes a marketing and patient-education website but no public developer/API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accompany-health.png
layout: provider
modified: '2026-08-15'
name: Accompany Health
nav: Providers
network: true
overview: 'Accompany Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, Home Care, and Telehealth.


  Accompany Health''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Accompany Health Plans Pricing
  plan_count: 0
  slug: accompany-health-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Accompany Health Rate Limits
  slug: accompany-health-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 10.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 11.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accompany-health/accompany-health-2026-07-25T181437.png
security:
- kind: domain-security
  name: Accompany Health Domain Security
  slug: accompany-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: accompany-health
tags:
- Company
- Healthcare
- Primary Care
- Home Care
- Telehealth
- Behavioral Health
- Value-Based Care
- Medicaid
- Medicare
- HIPAA
website: https://www.accompanyhealth.com
---
