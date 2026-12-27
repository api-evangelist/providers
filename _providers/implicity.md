---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Implicity markets a "comprehensive API and integration framework for seamless data exchange with core hospital systems" and bidirectional EHR integration to hospital IT teams. The API host api.implici
  name: Implicity Platform API
  slug: implicity-platform-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/implicity/security/implicity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/implicity-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.implicity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://implicity.com/for-it-teams/
- group: operate
  title: ''
  type: Support
  url: https://implicity.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://implicity.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://implicity.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/implicity-healthcare
- group: start
  title: ''
  type: SignUp
  url: https://implicity.com/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.implicity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://implicity.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://implicity.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.implicity.com/
- group: build
  href: https://artifacts.apis.io/implicity/packages/implicity-packages.yml
  title: ''
  type: Packages
  url: packages/implicity-packages.yml
- group: design
  href: https://artifacts.apis.io/implicity/conformance/implicity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/implicity-conformance.yml
- group: auth
  href: https://artifacts.apis.io/implicity/security/implicity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/implicity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/implicity/llms/implicity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/implicity-llms.txt
- group: commercial
  href: https://artifacts.apis.io/implicity/plans/implicity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/implicity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/implicity/rate-limits/implicity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/implicity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/implicity/terms/implicity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/implicity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/implicity/privacy/implicity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/implicity-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/implicity/data-license/implicity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/implicity-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Implicity's IT-teams page advertises a "comprehensive API and integration framework for seamless data exchange with core hospital systems" but publishes no reference for it — the only route to it is the Request-a-Demo form, and the live API host api.implicity.com answers a bare text/plain "Not Found" on all 21 paths probed, including /openapi.json, /graphql, /metadata and /.well-known/smart-configuration.
  evidence:
  - status: 200
    url: https://implicity.com/for-it-teams/
  - status: 404
    url: https://api.implicity.com/openapi.json
  - status: 404
    url: https://api.implicity.com/fhir/metadata
  - status: 404
    url: https://implicity.com/developers
  - status: 200
    url: https://implicity.com/request-a-demo/
  reason: sales-gate
  state: gated
created: '2026-08-17'
description: Implicity is a Paris-based digital health company operating a vendor-neutral, cloud-based cardiac remote monitoring platform. Its software ingests and normalizes transmissions from cardiac implantable electronic devices (CIED) and implantable loop recorders across every major manufacturer, then applies AI-based triage to surface clinically actionable alerts for care teams. The product family spans CIED remote monitoring, heart-failure remote monitoring, an ILR ECG Analyzer, AF alert management, SignalHF predictive AI, patient connectivity management, InLink in-clinic data capture, and an advanced research tool for academic medical centers and life-science partners. Implicity markets a bidirectional EHR/EMR integration and API framework to hospital IT teams, but publishes no public developer portal, API reference, or machine-readable contract; integration is arranged through its sales and IT teams. Security and compliance posture is published through a Bastion-hosted trust center
  covering ISO 27001:2022, ISO 13485, SOC 2 Type 2, HDS, C5, HIPAA, and GDPR.
image: https://implicity.com/wp-content/uploads/LOGO-WEBSITE-1-1200x234.png
layout: provider
modified: '2026-08-17'
name: Implicity
nav: Providers
network: true
overview: 'Implicity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Digital Health, Remote Patient Monitoring, and Cardiology.


  Implicity''s developer surface includes documentation, support, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Implicity Plans Pricing
  plan_count: 0
  slug: implicity-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Implicity Rate Limits
  slug: implicity-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 22.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 23.2
  provenance:
    conformance: first-party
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
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/implicity/implicity-2026-09-02T145839.png
security:
- kind: domain-security
  name: Implicity Domain Security
  slug: implicity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Implicity Trust Center
  slug: implicity-trust-center
  summary_line: ISO 27001:2022, ISO 13485, SOC 2 Type 2, HDS, C5, HIPAA, GDPR
slug: implicity
tags:
- Company
- Health Tech
- Digital Health
- Remote Patient Monitoring
- Cardiology
- Medical Devices
- Cardiac Implantable Electronic Devices
- Artificial Intelligence
- EHR Integration
- Interoperability
- France
website: https://www.implicity.com/
---
