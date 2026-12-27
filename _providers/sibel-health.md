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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The REST API behind Sibel Health's ANNE cloud hubs. The base https://api.sibelhealth.com/jsn/alpha is referenced directly by the JavaScript bundle of the company's own datahub.sibelhealth.com single-p
  name: Sibel Health ANNE Cloud API
  slug: sibel-health-anne-cloud-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/sibel-health/rate-limits/sibel-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sibel-health-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sibel-health/security/sibel-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sibel-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sibel-health/security/sibel-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sibel-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sibelhealth.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sibelhealth.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sibelhealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sibelhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sibelhealth.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://sibelhealth.com/request-demo/
- group: auth
  title: ''
  type: Security
  url: https://sibelhealth.com/security/
- group: agent
  href: https://artifacts.apis.io/sibel-health/llms/sibel-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sibel-health-llms.txt
- group: build
  href: https://artifacts.apis.io/sibel-health/packages/sibel-health-packages.yml
  title: ''
  type: Packages
  url: packages/sibel-health-packages.yml
- group: design
  href: https://artifacts.apis.io/sibel-health/conformance/sibel-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sibel-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sibel-health/plans/sibel-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sibel-health-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sibel-health/conformance/sibel-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sibel-health-conformance.yml
- group: company
  title: ''
  type: Blog
  url: https://sibelhealth.com/news/
- group: other
  title: ''
  type: Publications
  url: https://sibelhealth.com/publications/
- group: commercial
  href: https://artifacts.apis.io/sibel-health/terms/sibel-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sibel-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sibel-health/privacy/sibel-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sibel-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sibel-health/eligibility/sibel-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sibel-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sibel-health/data-license/sibel-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sibel-health-data-license.yml
coverage:
  checked: '2026-08-27'
  detail: Sibel Health runs a live AWS API Gateway at api.sibelhealth.com/jsn/alpha — the base its own datahub.sibelhealth.com application calls — but every path, including /openapi.json and /.well-known/*, returns 403 to an anonymous caller, there is no developer portal (developer.sibelhealth.com has a valid certificate but never answers), and the SDK that two August 2024 FDA clearances were granted for is released only to strategic partners, so the contract is reachable only with an active tenant or signed agreement.
  evidence:
  - status: 403
    url: https://api.sibelhealth.com/jsn/alpha
  - status: 403
    url: https://api.sibelhealth.com/openapi.json
  - status: <no response>
    url: https://developer.sibelhealth.com/
  - status: 200
    url: https://sibelhealth.com/page-sitemap.xml
  reason: customer-only-docs
  state: gated
created: '2026-08-27'
description: 'Sibel Health, Inc. is a Chicago-based medical technology company, with an international office in Seoul, South Korea, that builds the FDA-cleared ANNE platform for continuous clinical-grade vital-sign monitoring. The platform pairs soft, flexible, rechargeable wearable sensors — ANNE Chest (worn at the suprasternal notch), ANNE Limb, and the ADAM sensor — with an ANNE Hub gateway, AI-enabled data analytics, and an integrated mobile plus cloud software platform. It is used across neonatal, pediatric, maternal, adult inpatient, hospital-at-home, remote patient monitoring, sleep diagnostic and decentralized clinical trial settings. Sibel operates a customer-facing cloud (per-tenant hubs such as datahub.sibelhealth.com and emory.hub.sibelhealth.com) backed by a live REST API at api.sibelhealth.com, and in August 2024 received two additional FDA clearances that let ANNE Chest and ANNE Limb interoperate with third-party software applications through a Sibel software development kit.
  Neither that API nor that SDK is publicly documented: there is no developer portal, no published OpenAPI or other machine-readable contract, no public SDK package on any registry, and access is arranged through the company sales and partnership process.'
image: https://sibelhealth.com/wp-content/uploads/2023/03/sibel.png
layout: provider
modified: '2026-08-27'
name: Sibel Health
nav: Providers
network: true
overview: 'Sibel Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Medical Devices, and Remote Patient Monitoring.


  Sibel Health''s developer surface includes support, signup flow, engineering blog, and 18 more developer resources.'
plans:
- name: Sibel Health Plans Pricing
  plan_count: 0
  slug: sibel-health-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Sibel Health Rate Limits
  slug: sibel-health-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 12.1
      score: 29.6
      weight: 0.15
    base: 21.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.17
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sibel-health/sibel-health-2026-09-02T155343.png
security:
- kind: authentication
  name: Sibel Health Authentication
  slug: sibel-health-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sibel Health Domain Security
  slug: sibel-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sibel Health Vulnerability Disclosure
  slug: sibel-health-vulnerability-disclosure
  summary_line: no policy recorded
slug: sibel-health
tags:
- Company
- Health
- Healthcare
- Medical Devices
- Remote Patient Monitoring
- Wearables
- Digital Health
- Vital Signs
- Clinical Trials
- Sensors
- IoT
- Sleep
website: https://sibelhealth.com/
---
