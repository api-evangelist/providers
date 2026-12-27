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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://acto.com/
- group: company
  title: ''
  type: Blog
  url: https://acto.com/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://acto.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.acto.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acto.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acto.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.acto.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.acto.com/
- group: auth
  href: https://artifacts.apis.io/acto/security/acto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/acto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/acto/security/acto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acto-domain-security.yml
- group: design
  href: https://artifacts.apis.io/acto/lifecycle/acto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/acto/conformance/acto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acto-conformance.yml
- group: build
  href: https://artifacts.apis.io/acto/packages/acto-packages.yml
  title: ''
  type: Packages
  url: packages/acto-packages.yml
- group: commercial
  href: https://artifacts.apis.io/acto/plans/acto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acto/rate-limits/acto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acto-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/acto/llms/acto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acto-llms.txt
- group: commercial
  href: https://artifacts.apis.io/acto/terms/acto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acto/privacy/acto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acto/eligibility/acto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acto-eligibility.yml
coverage:
  checked: '2026-09-06'
  detail: ACTO ships an enterprise Life Sciences SaaS with no developer program of any kind — api./developers./developer./docs./portal.acto.com are all NXDOMAIN, /openapi.json /swagger.json /api-docs and every /.well-known/ path 404 on all six live ACTO hosts, and its only integration story is certified partner-side work CONSUMING Veeva Vault APIs, so there is no ACTO contract to harvest.
  evidence:
  - status: 404
    url: https://acto.com/openapi.json
  - status: 404
    url: https://acto.com/llms.txt
  - status: 404
    url: https://acto.com/pricing/
  - status: 404
    url: https://acto.com/.well-known/security.txt
  - status: 404
    url: https://acto.com/.well-known/agent-card.json
  - status: 404
    url: https://app.acto.com/openapi.json
  - status: 200
    url: https://acto.com/partners/actoverse/
  - status: 403
    url: https://trust.acto.com/
  reason: no-developer-program
  state: none
created: '2026-09-06'
description: ACTO is a Toronto-headquartered Life Sciences software company whose Intelligent Field Excellence (IFE) platform prepares biopharmaceutical, biotech and medtech commercial and medical field teams for healthcare-provider conversations. The platform is organized into three product pillars — Educate (learning, certification and MLR-approved content delivery), Engage (coaching, AI roleplay and practice through capabilities such as TalkTRx, CXZone, Journeys and the OmniSight dashboard) and Augment (real-time in-field support, including the LAICA assistant and role-based "SuperAgent" AI) — and is sold to enterprise Life Sciences organizations rather than to developers. ACTO states it supports more than 50,000 field professionals across 100+ countries and is a Veeva Gold Product Partner with validated integrations into Veeva Vault CRM, PromoMats and MedComms, plus an ACTOverse partner marketplace of pre-vetted content, data and services vendors. It is a validated platform compliant
  with FDA 21 CFR Part 11 and publishes SOC 2 Type 2, ISO/IEC 27001 and GDPR posture through a SafeBase trust center. ACTO publishes no public developer portal, no API reference and no machine-readable contract of any kind — its integration surface is delivered as certified, partner-side work against Veeva's APIs rather than as a first-party public API.
image: https://acto.com/wp-content/uploads/2022/10/Logo-1200x347.png
layout: provider
modified: '2026-09-06'
name: ACTO
nav: Providers
network: true
overview: 'ACTO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Life Sciences, Pharmaceuticals, Sales Enablement, LMS, and Field Force Effectiveness.


  ACTO''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: ACTO Plans Pricing
  plan_count: 0
  slug: acto-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: ACTO Rate Limits
  slug: acto-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acto/acto-2026-10-11T092721.png
security:
- kind: domain-security
  name: ACTO Domain Security
  slug: acto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ACTO Trust Center
  slug: acto-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, GDPR, FDA 21 CFR Part 11
slug: acto
tags:
- Life Sciences
- Pharmaceuticals
- Sales Enablement
- LMS
- Field Force Effectiveness
- Medical Affairs
- Commercial Excellence
- Training and Certification
- Omnichannel Engagement
- Artificial Intelligence
- Medical Devices
- Biotechnology
- Content Management
- Healthcare
website: https://acto.com/
---
