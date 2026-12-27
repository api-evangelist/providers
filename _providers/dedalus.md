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
  href: https://artifacts.apis.io/dedalus/plans/dedalus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dedalus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dedalus/rate-limits/dedalus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dedalus-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/dedalus/security/dedalus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dedalus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dedalus.com/global/en/
- group: company
  title: ''
  type: Blog
  url: https://www.dedalus.com/global/en/perspectives/
- group: company
  title: ''
  type: News
  url: https://www.dedalus.com/global/en/media/news/
- group: operate
  title: ''
  type: Support
  url: https://www.dedalus.com/global/en/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dedalus.com/global/en/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dedalus.com/global/en/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.dedalus.com/global/en/about-us/regulatory-compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Dedalus-healthcare-ohc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dedalus-group/
- group: company
  title: ''
  type: Jobs
  url: https://www.dedalus.com/global/en/working-at-dedalus/
- group: design
  href: https://artifacts.apis.io/dedalus/conformance/dedalus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dedalus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dedalus/llms/dedalus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dedalus-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dedalus/terms/dedalus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dedalus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dedalus/privacy/dedalus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dedalus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dedalus/eligibility/dedalus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dedalus-eligibility.yml
coverage:
  checked: '2026-09-02'
  detail: Dedalus markets an "API economy" and an HL7 FHIR API management component inside DC4H, but every product page ends at a "request a demo" contact form instead of a reference — there is no developer host at all (developer/developers/api/docs.dedalus.com are NXDOMAIN) and every /.well-known/, /llms.txt and /openapi.json path on www.dedalus.com 301s to the corporate homepage.
  evidence:
  - status: 200
    url: https://www.dedalus.com/global/en/our-offer/products/dc4h/
  - status: 301
    url: https://www.dedalus.com/openapi.json
  - status: 301
    url: https://www.dedalus.com/.well-known/agent-card.json
  - status: 0
    url: https://developer.dedalus.com/
  reason: sales-gate
  state: gated
created: '2026-09-02'
description: Dedalus Group is a European healthcare and diagnostics software provider headquartered in Florence, Italy, supplying clinical information systems, electronic patient records, laboratory and diagnostic imaging software to hospitals, laboratories and care networks across roughly 40 countries. Its product estate includes the ORBIS and ORBIS U electronic patient record suites, the Lorenzo EPR in the UK, X1.V1 in Italy, and DC4H (Digital Connect 4 Health) / Open Health Connect, an HL7 FHIR-based interoperability and longitudinal-patient-record platform the company markets under an "API economy" model. Dedalus states that DC4H exposes an FHIR API management component that third-party developers can build against, and the company participates in the openEHR community, but as of this profiling pass it publishes no public developer portal, no API reference, no OpenAPI or FHIR CapabilityStatement, and no sandbox on any dedalus.com host — integration access runs through a sales and customer-support
  motion rather than a self-serve developer surface.
image: https://www.dedalus.com/global/wp-content/uploads/sites/9/2023/12/logo_Site-Image.jpg
layout: provider
modified: '2026-09-02'
name: Dedalus
nav: Providers
network: true
overview: 'Dedalus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Electronic Health Records, and Interoperability.


  Dedalus'' developer surface includes engineering blog, product news, support, and 15 more developer resources.'
plans:
- name: Dedalus Plans Pricing
  plan_count: 0
  slug: dedalus-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Dedalus Rate Limits
  slug: dedalus-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 16.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 16.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dedalus/dedalus-2026-10-11T103633.png
security:
- kind: domain-security
  name: Dedalus Domain Security
  slug: dedalus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dedalus
tags:
- Company
- Healthcare
- Health IT
- Electronic Health Records
- Interoperability
- FHIR
- HL7
- openEHR
- Clinical Software
- Laboratory Information Systems
- Medical Imaging
- Europe
website: https://www.dedalus.com/global/en/
---
