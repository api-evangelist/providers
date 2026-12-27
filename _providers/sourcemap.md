---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
    markdown_negotiation: true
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
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sourcemap describes a secure real-time RESTful API used to integrate the traceability platform with ERP and enterprise data stacks (SAP, Salesforce Net Zero Cloud, Databricks) and with customs portals
  name: Sourcemap Platform API
  slug: sourcemap-platform-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/sourcemap/security/sourcemap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcemap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sourcemap.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sourcemap.com/blog
- group: operate
  title: ''
  type: Support
  url: https://info.sourcemap.com/supplier-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sourcemap.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sourcemap.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/sourcemap/llms/sourcemap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcemap-llms.txt
- group: design
  href: https://artifacts.apis.io/sourcemap/conformance/sourcemap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sourcemap-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sourcemap/conformance/sourcemap-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sourcemap-conformance.yml
- group: design
  href: https://artifacts.apis.io/sourcemap/lifecycle/sourcemap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sourcemap-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sourcemap.com/
- group: commercial
  href: https://artifacts.apis.io/sourcemap/plans/sourcemap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sourcemap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sourcemap/rate-limits/sourcemap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sourcemap-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/sourcemap/packages/sourcemap-packages.yml
  title: ''
  type: Packages
  url: packages/sourcemap-packages.yml
- group: commercial
  href: https://artifacts.apis.io/sourcemap/terms/sourcemap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sourcemap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sourcemap/privacy/sourcemap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sourcemap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sourcemap/eligibility/sourcemap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sourcemap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sourcemap/ai-preferences/sourcemap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sourcemap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sourcemap/data-license/sourcemap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sourcemap-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: Sourcemap markets "a secure real-time RESTful API" on its integrations page, and api.sourcemap.com does resolve to an Azure Application Gateway fronting a Kong router, but every anonymous path is refused with 403 Access Forbidden and x-robots-tag "noindex, nofollow, noarchive" while the 379-URL sitemap contains no developer, docs, reference, or pricing page at all — the only route to the contract is the Request a Demo form.
  evidence:
  - status: 403
    url: https://api.sourcemap.com/openapi.json
  - status: 404
    url: https://api.sourcemap.com/v1/openapi.json
  - status: 404
    url: https://www.sourcemap.com/pricing
  - status: 401
    url: https://status.sourcemap.com/
  - status: 200
    url: https://www.sourcemap.com/company/request-a-demo
  - status: 200
    url: https://www.sourcemap.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-28'
description: 'Sourcemap is an enterprise supply chain transparency and due diligence software company, founded at the MIT Media Lab by Leonardo Bonanni and headquartered in New York. Its platform performs n-tier supply chain mapping, automated sub-supplier discovery, bill-of-materials mapping, transaction-level chain-of-custody traceability, supplier watchlist screening and AI document review, so that brands and manufacturers can meet regulatory obligations including the EU Deforestation Regulation (EUDR), the Uyghur Forced Labor Prevention Act (UFLPA), the Corporate Sustainability Due Diligence Directive (CSDDD), CTPAT, conflict minerals rules and Section 232 tariff and customs enforcement. Sourcemap describes a real-time RESTful API and a data pipeline that moves structured data in both directions with SAP, Salesforce Net Zero Cloud, Databricks and the EU TRACES customs portal, but that API is sold and provisioned as part of an enterprise engagement: there is no public developer portal,
  no published API reference, no pricing page and no machine-readable contract on any Sourcemap host. Customers include Ferrero, Hershey, Woolworths and AG1.'
image: https://www.sourcemap.com/modules/core/client/img/brand/logo.png
layout: provider
modified: '2026-08-28'
name: Sourcemap
nav: Providers
network: true
overview: 'Sourcemap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Traceability, Supply Chain Transparency, and Due Diligence.


  Sourcemap''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: Sourcemap Plans Pricing
  plan_count: 0
  slug: sourcemap-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Sourcemap Rate Limits
  slug: sourcemap-rate-limits
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 18.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sourcemap/sourcemap-2026-09-02T160303.png
security:
- kind: domain-security
  name: Sourcemap Domain Security
  slug: sourcemap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sourcemap
tags:
- Company
- Supply Chain
- Traceability
- Supply Chain Transparency
- Due Diligence
- Regulatory Compliance
- ESG
- Sustainability
- Risk Management
- Logistics
- Manufacturing
website: https://www.sourcemap.com/
---
