---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/digitalbpm/plans/digitalbpm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digitalbpm-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/digitalbpm/llms/digitalbpm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digitalbpm-llms.txt
- group: other
  href: https://artifacts.apis.io/digitalbpm/hosts/digitalbpm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digitalbpm-hosts.yml
- group: other
  href: https://artifacts.apis.io/digitalbpm/vendors/digitalbpm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digitalbpm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/digitalbpm/security/digitalbpm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitalbpm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://digitalbpm.io/
- group: docs
  title: ''
  type: Documentation
  url: https://digitalbpm.io/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://digitalbpm.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://digitalbpm.io/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://digitalbpm.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://digitalbpm.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.digitalbpm.io/app/registration
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digitalbpm.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://digitalbpm.io/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://digitalbpm.io/cookie-policy/
- group: commercial
  href: https://artifacts.apis.io/digitalbpm/terms/digitalbpm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digitalbpm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digitalbpm/privacy/digitalbpm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digitalbpm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digitalbpm/eligibility/digitalbpm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digitalbpm-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/digitalbpm/data-license/digitalbpm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digitalbpm-data-license.yml
coverage:
  checked: '2026-10-18'
  detail: The provider's documentation pages are HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://digitalbpm.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: DigitalBPM provides a no‑code automation platform that enables businesses to integrate SaaS applications without writing code. It offers a visual workflow builder, pre‑built connectors for popular services, and the ability to create custom integrations. Targeted at small to medium‑size teams, DigitalBPM aims to streamline processes, reduce manual effort, and accelerate digital transformation across enterprises.
image: https://digitalbpm.io/storage/2025/11/Home-Opengraph-v2-1-2.jpg
layout: provider
modified: '2026-10-16'
name: DigitalBPM
nav: Providers
network: true
overview: 'DigitalBPM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, No-Code, Software-as-a-Service, and Integration.


  DigitalBPM''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: DigitalBPM Plans Pricing
  plan_count: 4
  slug: digitalbpm-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 23.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digitalbpm/digitalbpm-2026-11-03T130713.png
security:
- kind: domain-security
  name: DigitalBPM Domain Security
  slug: digitalbpm-domain-security
  summary_line: TLSv1.3 · HSTS
slug: digitalbpm
tags:
- Company
- Automation
- No-Code
- Software-as-a-Service
- Integration
website: https://digitalbpm.io/
---
