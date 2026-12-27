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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/askacharge-com/plans/askacharge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askacharge-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/askacharge-com/llms/askacharge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askacharge-com-llms.txt
- group: other
  href: https://artifacts.apis.io/askacharge-com/hosts/askacharge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askacharge-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askacharge.com/askacharge/en/legal-notice.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askacharge.com/askacharge/en/privacy.html
- group: start
  title: ''
  type: Login
  url: https://askacharge.com/askacharge/login
- group: company
  title: ''
  type: Blog
  url: https://askacharge.com/askacharge/blog/
- group: auth
  href: https://artifacts.apis.io/askacharge-com/security/askacharge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askacharge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askacharge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://askacharge.com/askacharge/docs.html
- group: commercial
  title: ''
  type: Pricing
  url: https://askacharge.com/askacharge/precios.html
- group: commercial
  href: https://artifacts.apis.io/askacharge-com/terms/askacharge-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askacharge-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askacharge-com/privacy/askacharge-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askacharge-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askacharge-com/eligibility/askacharge-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askacharge-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/askacharge-com/data-license/askacharge-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askacharge-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: The site provides only a consumer‑facing web portal with no public developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://askacharge.com/
  reason: tenant-only
  state: none
created: '2026-11-01'
description: Aska Charge provides a cloud‑based CSMS platform for operators of electric vehicle charging stations. The service offers real‑time monitoring, remote OCPP command control, billing integration with Stripe, multi‑brand white‑labeling, and a roaming hub for revenue sharing among operators. It supports both B2B operators and fleet managers, with features like automated tax invoicing, power‑distribution without civil works, and customizable pricing plans. The platform is SaaS, GDPR‑compliant, and available in Spanish and English, targeting hotels, parking facilities, fleets, installers, and municipalities.
layout: provider
modified: '2026-11-01'
name: Aska Charge
nav: Providers
network: true
overview: 'Aska Charge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Vehicles, Software-as-a-Service, Charging, Fleet Management, and Billing.


  Aska Charge''s developer surface includes engineering blog, documentation, pricing, and 12 more developer resources.'
plans:
- name: Aska Charge Plans Pricing
  plan_count: 10
  slug: askacharge-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.58
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askacharge-com/askacharge-com-2026-12-08T192935.png
security:
- kind: domain-security
  name: Aska Charge Domain Security
  slug: askacharge-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: askacharge-com
tags:
- Electric Vehicles
- Software-as-a-Service
- Charging
- Fleet Management
- Billing
website: https://askacharge.com/
---
