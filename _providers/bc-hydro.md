---
access_model:
  confidence: high
  label: Free · Own-account customer login required
  onboarding: unknown
  pricing: free
  public: false
  source:
  - documentation
  - authentication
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
    rate_limit_signal: false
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
- group: auth
  href: https://artifacts.apis.io/bc-hydro/security/bc-hydro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bc-hydro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bc-hydro/authentication/bc-hydro-authentication.yml
  title: Authentication profile — MyHydro customer SSO, no third-party auth
  type: Authentication
  url: authentication/bc-hydro-authentication.yml
- group: design
  href: https://artifacts.apis.io/bc-hydro/conventions/bc-hydro-conventions.yml
  title: Data-surface conventions (file export + undocumented outage feed)
  type: Conventions
  url: conventions/bc-hydro-conventions.yml
- group: design
  href: https://artifacts.apis.io/bc-hydro/conformance/bc-hydro-conformance.yml
  title: Standards conformance and regulatory posture
  type: Conformance
  url: conformance/bc-hydro-conformance.yml
- group: design
  href: https://artifacts.apis.io/bc-hydro/lifecycle/bc-hydro-lifecycle.yml
  title: Lifecycle — no API versioning, deprecation, SLA or status page
  type: Lifecycle
  url: lifecycle/bc-hydro-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/bc-hydro/packages/bc-hydro-packages.yml
  title: Package registry search — no first-party SDK
  type: Packages
  url: packages/bc-hydro-packages.yml
- group: docs
  href: https://artifacts.apis.io/bc-hydro/json-schema/bc-hydro-outages-map.json
  title: Schema derived from BC Hydro's undocumented public outage-map JSON feed — not a BC Hydro API or contract
  type: JSONSchema
  url: json-schema/bc-hydro-outages-map.json
- group: agent
  href: https://artifacts.apis.io/bc-hydro/llms/bc-hydro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bc-hydro-llms.txt
- group: auth
  title: NERC CIP-013-2 supply-chain cybersecurity requirements for suppliers
  type: Compliance
  url: https://www.bchydro.com/work-with-us/suppliers/doing-business-with-bchydro/contractor-cybersecurity.html
- group: company
  title: ''
  type: Website
  url: https://www.bchydro.com/
- group: company
  title: ''
  type: About
  url: https://www.bchydro.com/about.html
- group: docs
  title: ''
  type: Documentation
  url: https://app.bchydro.com/accounts-billing/bill-payment/view-bill.html
- group: docs
  title: ''
  type: Documentation
  url: https://app.bchydro.com/accounts-billing/rates-energy-use/access-load-data.html
- group: auth
  title: MyHydro log in (customer-portal SSO — the only authentication that exists)
  type: Authentication
  url: https://www.bchydro.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.bchydro.com/contact.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://app.bchydro.com/accounts-billing/get-help.html
- group: commercial
  title: Legal (website terms)
  type: TermsOfService
  url: https://www.bchydro.com/siteinfo/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bchydro.com/siteinfo/privacy.html
- group: other
  title: ''
  type: Accessibility
  url: https://www.bchydro.com/toolbar/about/accountability_reports/accessibility.html
- group: company
  title: ''
  type: Blog
  url: https://www.bchydro.com/news/press_centre.html
- group: company
  title: ''
  type: News
  url: https://www.bchydro.com/news.html
- group: other
  title: Terms, conditions & pricing (BCUC-approved electric tariff)
  type: Tariff
  url: https://www.bchydro.com/toolbar/about/strategies-plans-regulatory/tariffs-terms-conditions.html
- group: other
  title: BC Data Catalogue — one 2013 mapping dataset, published by the Province
  type: OpenData
  url: https://catalogue.data.gov.bc.ca/organization/bc-hydro-and-power-authority
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bc-hydro
- group: other
  title: ''
  type: Regulator
  url: https://www.bcuc.com/
- group: other
  title: ''
  type: Standard
  url: https://www.greenbuttonalliance.org/
- group: commercial
  href: https://artifacts.apis.io/bc-hydro/terms/bc-hydro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bc-hydro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bc-hydro/privacy/bc-hydro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bc-hydro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bc-hydro/compliance/bc-hydro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bc-hydro-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/bc-hydro/data-license/bc-hydro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bc-hydro-data-license.yml
created: '2026-07-27'
description: 'British Columbia Hydro and Power Authority (BC Hydro) is a provincial Crown corporation whose sole shareholder is the Province of British Columbia, and which states that it generates and delivers electricity to "95% of the population of B.C." and serves "over five million people." It is the vertically integrated end of the value chain in a market with no retail competition: BC Hydro owns the generation fleet (predominantly large hydroelectric), owns and operates the provincial transmission and distribution system, and is the monopoly retailer that bills the customer — all under rate regulation by the B.C. Utilities Commission (BCUC), not under any consumer data right. That regulatory fact drives the entire API posture. Ontario Regulation 633/21 compels Ontario distributors to implement Green Button Download My Data and Connect My Data; British Columbia has no equivalent, and no Canadian federal energy data mandate exists. BC Hydro has nonetheless adopted Green Button voluntarily
  — but only the file half of it. BC Hydro''s own MyHydro billing pages state that a customer can "Download a CSV or Green Button XML file with your metered electricity use," available through the previous day and up to three years back. There is no Connect My Data, no OAuth authorization surface, no third-party vendor onboarding, and no published resource base URI: a third party cannot obtain a customer''s usage data through any documented API, only the account holder can, by logging in and downloading a file. On the market-data side the picture is just as closed. There is no developer.bchydro.com, api.bchydro.com, data.bchydro.com or docs.bchydro.com (all DNS failures), no /developers, /api or /data path, no OpenAPI or Swagger definition anywhere, and no open data portal. Wholesale transmission information is posted to an OATI-hosted OASIS node that only registered transmission customers may use, and the BCUC-ordered transaction-data postings are documents rather than feeds. The single
  deliberate open-data artifact is one 2013 mapping layer published to the provincial BC Data Catalogue under the org "bc-hydro-and-power-authority." The finding is a utility that is closed on both axes: consumer data exists in a real standard but only as a human-initiated download behind a customer login, and grid/market data is either registration-gated or absent.'
image: https://www.bchydro.com/content/experience-fragments/bchydro-web/header/master/_jcr_content/root/container/container/image.coreimg.svg/1723787760686/logo-bchydro.svg
json_schemas:
- name: BC Hydro outage map feed record
  property_count: 0
  slug: bc-hydro-outages-map
layout: provider
modified: '2026-07-27'
name: BC Hydro
nav: Providers
network: true
overview: 'BC Hydro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Canada, Utilities, Electricity, and Crown Corporation.


  BC Hydro''s developer surface includes authentication, documentation, support, engineering blog, product news, and 25 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 13.2
      score: 25.6
      weight: 0.15
    base: 18.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: green-button
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bc-hydro/bc-hydro-2026-08-07T162216.png
security:
- kind: authentication
  name: BC Hydro Authentication
  slug: bc-hydro-authentication
  summary_line: session-sso · 1 scheme
- kind: domain-security
  name: BC Hydro Domain Security
  slug: bc-hydro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bc-hydro
tags:
- Energy
- Canada
- Utilities
- Electricity
- Crown Corporation
- Hydroelectric
- Renewables
- Grid
- Transmission
- Distribution
- Smart Metering
- Green Button
- Energy Data
- EV Charging
website: https://www.bchydro.com/
---
