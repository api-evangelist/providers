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
  href: https://artifacts.apis.io/affy-medtech/plans/affy-medtech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/affy-medtech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/affy-medtech/rate-limits/affy-medtech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/affy-medtech-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/affy-medtech/security/affy-medtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/affy-medtech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://affymedtech.com/
- group: design
  href: https://artifacts.apis.io/affy-medtech/conformance/affy-medtech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/affy-medtech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/affy-medtech/llms/affy-medtech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/affy-medtech-llms.txt
coverage:
  checked: '2026-09-02'
  detail: affymedtech.com serves a 1,235-byte "Coming Soon" placeholder and returns a real 404 on every other path including /docs, /openapi.json and all eight probed /.well-known/ documents, while api., docs., developer. and portal. subdomains of affymedtech.com do not resolve in DNS at all — the Lynx platform is sold and deployed as an enterprise hospital system with no public developer program of any kind.
  evidence:
  - status: 200
    url: https://affymedtech.com/
  - status: 404
    url: https://affymedtech.com/openapi.json
  - status: 404
    url: https://affymedtech.com/docs
  - status: 404
    url: https://affymedtech.com/.well-known/agent-card.json
  - status: 404
    url: https://affymedtech.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: Affy MedTech is a UK- and Netherlands-based health technology company behind Lynx, a modular, cloud-hosted platform for hospitals and healthcare delivery organisations that consolidates authoritative treatment information, patient booking, electronic medical records, clinical documentation, billing and claims validation, reporting, remote diagnostics and ambulatory ECG into a single system. Its Patient Interaction Module gives patients access to their own records, prescriptions, diagnostic images and treatment plans with self-service booking, digital consent and online payment, while the Super Switch Module acts as a real-time integration bridge between hospital systems such as radiology, laboratory and billing. The platform is marketed alongside Total Doctor / Total Health and is deployed by international hospital groups as well as smaller clinics and specialist centres. Affy MedTech is a Silver Industry Partner of openEHR International and operates alongside Vertice Software
  Solutions, which publishes Lynx in other markets. AFFY MEDTECH UKI LTD (company number 17000777) was incorporated in England on 30 January 2026 and is controlled by Affy Medtech B.V. of Amsterdam. As of September 2026 affymedtech.com serves only a "Coming Soon" placeholder and the company publishes no public developer program, API reference or machine-readable contract.
image: https://openehr.org/wp-content/uploads/2026/05/300x300-17.png
layout: provider
modified: '2026-09-02'
name: Affy MedTech
nav: Providers
network: true
overview: Affy MedTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Electronic Health Records, and openEHR.
plans:
- name: Affy MedTech Plans Pricing
  plan_count: 0
  slug: affy-medtech-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Affy MedTech Rate Limits
  slug: affy-medtech-rate-limits
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 4.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/affy-medtech/affy-medtech-2026-10-11T093028.png
security:
- kind: domain-security
  name: Affy MedTech Domain Security
  slug: affy-medtech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: affy-medtech
tags:
- Company
- Healthcare
- Health IT
- Electronic Health Records
- openEHR
- Hospital Management
- Medical Records
- Interoperability
- Remote Diagnostics
- United Kingdom
website: https://affymedtech.com/
---
