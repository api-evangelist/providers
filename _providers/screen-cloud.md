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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing digital signage content and devices.
  name: ScreenCloud API
  slug: screencloud-api
artifact_total: 4
common:
- group: start
  title: ''
  type: Login
  url: https://auth.screencloud.com/login
- group: commercial
  href: https://artifacts.apis.io/screen-cloud/plans/screen-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screen-cloud-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://screencloud.com/security
- group: design
  href: https://artifacts.apis.io/screen-cloud/conformance/screen-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screen-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screen-cloud/llms/screen-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screen-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/screen-cloud/well-known/screen-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screen-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/screen-cloud/hosts/screen-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screen-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/screen-cloud/vendors/screen-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screen-cloud-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://screencloud.com/apps/webhooks
- group: auth
  title: ''
  type: Security
  url: https://screencloud.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://screencloud.com/apps/news
- group: auth
  href: https://artifacts.apis.io/screen-cloud/security/screen-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/screen-cloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/screen-cloud/security/screen-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screen-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screen.cloud
- group: start
  title: ''
  type: DeveloperPortal
  url: https://screencloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screencloud.com/resources?content_types=articles
- group: start
  title: ''
  type: GettingStarted
  url: https://screencloud.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://screencloud.com/support
- group: company
  title: ''
  type: Blog
  url: https://screencloud.com/resources?content_types=articles
- group: commercial
  title: ''
  type: Pricing
  url: https://screencloud.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screencloud.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screencloud.com/privacy
- group: commercial
  href: https://artifacts.apis.io/screen-cloud/terms/screen-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/screen-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/screen-cloud/privacy/screen-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/screen-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/screen-cloud/compliance/screen-cloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/screen-cloud-compliance.yml
- group: other
  href: https://artifacts.apis.io/screen-cloud/eligibility/screen-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/screen-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/screen-cloud/ai-preferences/screen-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/screen-cloud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/screen-cloud/data-license/screen-cloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/screen-cloud-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Developer portal requires JavaScript rendering and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.screencloud.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: ScreenCloud provides a cloud‑based digital signage platform that lets users create, schedule, and display content across any screen or TV. The service supports a wide range of hardware, offers remote device management, integrates with popular apps, and includes analytics dashboards. It targets businesses of all sizes, from retail and education to healthcare and logistics, enabling centralized control of visual communications.
image: https://screencloud.com/img/meta/revamp/home.jpg
layout: provider
modified: '2026-10-28'
name: ScreenCloud
nav: Providers
network: true
overview: 'ScreenCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Signage, Software-as-a-Service, Cloud, and Marketing.


  ScreenCloud''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: ScreenCloud Plans Pricing
  plan_count: 3
  slug: screen-cloud-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/screen-cloud/screen-cloud-2026-11-03T142841.png
security:
- kind: domain-security
  name: ScreenCloud Domain Security
  slug: screen-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ScreenCloud Trust Center
  slug: screen-cloud-trust-center
  summary_line: SOC 2, GDPR
slug: screen-cloud
tags:
- Company
- Digital Signage
- Software-as-a-Service
- Cloud
- Marketing
website: https://screen.cloud
---
