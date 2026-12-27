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
- group: company
  title: ''
  type: Website
  url: https://www.adaptx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adaptx.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.adaptx.com/request-info
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MDmetrix
- group: company
  title: ''
  type: Newsroom
  url: https://www.adaptx.com/news
- group: auth
  href: https://artifacts.apis.io/adaptx/conformance/adaptx-conformance.yml
  title: ''
  type: Compliance
  url: conformance/adaptx-conformance.yml
- group: design
  href: https://artifacts.apis.io/adaptx/conformance/adaptx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaptx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adaptx/llms/adaptx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptx-llms.txt
- group: auth
  href: https://artifacts.apis.io/adaptx/security/adaptx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptx-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/adaptx/plans/adaptx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adaptx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adaptx/rate-limits/adaptx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adaptx-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/adaptx/privacy/adaptx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adaptx-privacy-policy.yml
coverage:
  checked: '2026-09-07'
  detail: AdaptX sells a hosted clinical-analytics application that its own team wires into a health system's EMR under contract — its 74-URL sitemap contains no developer, API, or docs page, /developers /api /docs all 404, and api./app./developer./docs.adaptx.com do not resolve in public DNS at all, so there is no developer program to gate or to read.
  evidence:
  - status: 404
    url: https://www.adaptx.com/developers
  - status: 404
    url: https://www.adaptx.com/docs
  - status: 404
    url: https://www.adaptx.com/openapi.json
  - status: 404
    url: https://www.adaptx.com/.well-known/api-catalog
  - status: 200
    url: https://www.adaptx.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-09-07'
description: AdaptX is a Seattle-based clinical performance management company (founded 2016 as MDMetrix, renamed AdaptX in 2021) whose self-serve platform reads a hospital's existing electronic medical record data and turns it into near-real-time analytics that clinical, quality, operational and finance leaders use to measure and reduce clinical variation. Customers include Seattle Children's, Memorial Hermann, Children's Minnesota, USA Health and Kittitas Valley Healthcare, with published case studies covering surgical capacity, emergency department time-to-triage, length of stay, anesthetic greenhouse-gas reduction and health-equity stratification. The product is delivered as a hosted SaaS application on AWS to contracted health systems; as of this profiling pass AdaptX publishes no public developer portal, API reference, or machine-readable API description.
image: https://cdn.prod.website-files.com/60a92df620b4624c09b5ac26/60fdb4f81a5ab2a0549dfbd7_Adaptx_webclip-01.png
layout: provider
modified: '2026-09-07'
name: AdaptX
nav: Providers
network: true
overview: 'AdaptX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Healthcare Analytics, Clinical Data, and Electronic Health Records.


  AdaptX''s developer surface includes support and 11 more developer resources.'
plans:
- name: AdaptX Plans Pricing
  plan_count: 0
  slug: adaptx-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: AdaptX Rate Limits
  slug: adaptx-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adaptx/adaptx-2026-10-11T092741.png
security:
- kind: domain-security
  name: AdaptX Domain Security
  slug: adaptx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adaptx
tags:
- Company
- Healthcare
- Healthcare Analytics
- Clinical Data
- Electronic Health Records
- Hospital Operations
- Quality Improvement
- Business Intelligence
- Software-as-a-Service
- Seattle
website: https://www.adaptx.com/
---
