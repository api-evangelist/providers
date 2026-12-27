---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.fluor.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fluor
- group: company
  title: ''
  type: Blog
  url: https://newsroom.fluor.com/rss/pressrelease.aspx
- group: operate
  title: ''
  type: Support
  url: https://www.fluor.com/contact-us/general
- group: start
  title: ''
  type: Login
  url: https://www.fluor.com/client-login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fluor.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fluor.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fluor/security/fluor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluor-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fluor/well-known/fluor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluor-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fluor/llms/fluor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluor-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fluor/terms/fluor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fluor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fluor/privacy/fluor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fluor-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/fluor/data-license/fluor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fluor-data-license.yml
coverage:
  checked: '2026-09-10'
  detail: Fluor sells engineering, procurement and construction services, not software — the fluor.com sitemap's 1,201 URLs contain no developer, API or documentation page, api/developer/developers/docs/apis.fluor.com all resolve NXDOMAIN, and the only machine-readable document served anywhere on the estate is an RFC 8414 OAuth metadata file belonging to the Eightfold recruiting platform running under careers.fluor.com.
  evidence:
  - status: 200
    url: https://www.fluor.com/sitemap.xml
  - status: 404
    url: https://www.fluor.com/llms.txt
  - status: 404
    url: https://www.fluor.com/openapi.json
  - status: 404
    url: https://www.fluor.com/.well-known/api-catalog
  - status: 200
    url: https://careers.fluor.com/.well-known/oauth-authorization-server
  reason: not-a-software-company
  state: none
created: '2026-03-21'
description: 'Fluor Corporation (NYSE: FLR) is a Fortune 500 engineering, procurement, construction and maintenance company headquartered in Irving, Texas. Fluor designs and builds capital projects and provides project-management services for energy, chemicals, life sciences, mining and metals, advanced technologies, infrastructure and government clients worldwide, and licenses its own process technologies such as Econamine FG Plus and Fluor Solvent. Fluor sells engineering and construction services rather than software: it operates no developer program, publishes no API reference, and serves no machine-readable API contract. Its business-to-business integration with suppliers runs inside SAP Ariba and Workday, whose contracts belong to those vendors. This is an independent API Evangelist profile of Fluor''s public surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fluor.png
layout: provider
modified: '2026-09-10'
name: Fluor
nav: Providers
network: true
overview: 'Fluor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Engineering, Construction, Procurement, and Project Management.


  Fluor''s developer surface includes engineering blog, support, and 11 more developer resources.'
press:
- date: ''
  title: Business Incubation – Accelerating Emerging Technologies
  url: https://www.fluor.com/services-and-expertise/innovation-and-expertise/business-incubation/
- date: ''
  title: Fluor Uses IBM Watson to Deliver Predictive Analytics ...
  url: https://www.prnewswire.com/news-releases/fluor-uses-ibm-watson-to-deliver-predictive-analytics-capability-for-megaprojects-300711688.html
- date: ''
  title: 'Fluor Corporation (FLR): This Industrial Stock Is Already ...'
  url: https://finance.yahoo.com/news/fluor-corporation-flr-industrial-stock-114846750.html
- date: ''
  title: Quarterly Results - Fluor Corporation - Financials
  url: https://fluorenterprisesinc2023rbcr.q4web.com/financials/quarterly-results/default.aspx
- date: ''
  title: Fluor Selected for Expansion of Large-Scale Biologics ...
  url: https://www.sttinfo.fi/tiedote/69952904/fluor-selected-for-expansion-of-large-scale-biologics-manufacturing-facility-in-scandinavia?publisherId=58763726
random_paper: 32
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fluor/fluor-2026-06-20T181338.png
security:
- kind: domain-security
  name: Fluor Domain Security
  slug: fluor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fluor Vulnerability Disclosure
  slug: fluor-vulnerability-disclosure
  summary_line: Hackerone
slug: fluor
tags:
- Fortune 500
- Engineering
- Construction
- Procurement
- Project Management
- Energy
- Infrastructure
- Mining
website: https://www.fluor.com
---
