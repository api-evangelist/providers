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
api_count: 1
apis:
- description: Production API host operated by 4G Clinical on AWS API Gateway at api.4gclinical.com. Anonymous requests to every probed path return HTTP 403 ForbiddenException, so no route, contract or discovery doc
  name: 4G Clinical API
  slug: 4g-clinical-api
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.4gclinical.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.4gclinical.com/
- group: company
  title: ''
  type: Blog
  url: https://www.4gclinical.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.4gclinical.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/4GClinical
- group: start
  title: ''
  type: Login
  url: https://portal.4gclinical.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.4gclinical.com/legal
- group: auth
  title: ''
  type: Compliance
  url: https://www.4gclinical.com/trust-center
- group: auth
  title: ''
  type: Security
  url: https://www.4gclinical.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/4gclinical/security/4gclinical-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/4gclinical-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/4gclinical/security/4gclinical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/4gclinical-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/4gclinical/security/4gclinical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4gclinical-domain-security.yml
- group: design
  href: https://artifacts.apis.io/4gclinical/conformance/4gclinical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/4gclinical-conformance.yml
- group: design
  href: https://artifacts.apis.io/4gclinical/lifecycle/4gclinical-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/4gclinical-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/4gclinical/plans/4gclinical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/4gclinical-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/4gclinical/rate-limits/4gclinical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/4gclinical-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/4gclinical/packages/4gclinical-packages.yml
  title: ''
  type: Packages
  url: packages/4gclinical-packages.yml
- group: agent
  href: https://artifacts.apis.io/4gclinical/llms/4gclinical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4gclinical-llms.txt
- group: other
  href: https://artifacts.apis.io/4gclinical/privacy/4gclinical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4gclinical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4gclinical/compliance/4gclinical-compliance.yml
  title: ''
  type: Attestations
  url: compliance/4gclinical-compliance.yml
coverage:
  checked: '2026-09-05'
  detail: 4G Clinical runs a live production API host at api.4gclinical.com (AWS API Gateway) that answers HTTP 403 ForbiddenException to every anonymous path including /openapi.json and /.well-known/*, and its 360-URL sitemap contains no developer portal, API reference or machine-readable contract — the 4G DataHub and Enterprise Prancer Integrations surfaces are described only in marketing prose and scoped inside a sponsor engagement.
  evidence:
  - status: 403
    url: https://api.4gclinical.com/openapi.json
  - status: 403
    url: https://api.4gclinical.com/.well-known/oauth-protected-resource
  - status: 200
    url: https://www.4gclinical.com/clinical-data-integrations-reporting
  - status: 404
    url: https://www.4gclinical.com/pricing
  reason: customer-only-docs
  state: gated
created: '2026-09-05'
description: '4G Clinical is a clinical-trial technology company headquartered in Wellesley, Massachusetts, building randomization and trial supply management (RTSM) software for biotech, pharmaceutical and CRO sponsors. Its flagship platform, Prancer RTSM, uses natural language processing to read a written RTSM specification and generate a deployable randomization and supply system, and is sold alongside Prancer Lite for early-phase studies, the Prancer RTSM Inventory Platform for investigator-sponsored trials, 4C Supply for clinical supply forecasting and scenario planning, and 4G DataHub for portfolio-level study data delivery. The company operates a production API host at api.4gclinical.com and markets API-enabled data access, Enterprise Prancer Integrations and EDC/CTMS/depot connectivity, but publishes no public developer portal, API reference or machine-readable contract: integration scope is settled inside a sponsor engagement rather than on the public web.'
image: https://www.4gclinical.com/hubfs/4G-Clinical-logo-black.svg
layout: provider
modified: '2026-10-06'
name: 4G Clinical
nav: Providers
network: true
overview: '4G Clinical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Trials, Life Sciences, Randomization, Trial Supply Management, and RTSM.


  4G Clinical''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: 4G Clinical Plans Pricing
  plan_count: 0
  slug: 4gclinical-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: 4G Clinical Rate Limits
  slug: 4gclinical-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 12.1
      score: 21.2
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/4gclinical/4gclinical-2026-10-11T092122.png
security:
- kind: domain-security
  name: 4G Clinical Domain Security
  slug: 4gclinical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 4G Clinical Vulnerability Disclosure
  slug: 4gclinical-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: 4G Clinical Trust Center
  slug: 4gclinical-trust-center
  summary_line: SOC 2 Type 2, EU-US Data Privacy Framework (incl. UK Extension and Swiss-US DPF), EcoVadis, United Nations Global Compact
slug: 4gclinical
tags:
- Clinical Trials
- Life Sciences
- Randomization
- Trial Supply Management
- RTSM
- Clinical Supply Chain
- Pharmaceuticals
- Healthcare
- Forecasting
- Company
website: https://www.4gclinical.com/
---
