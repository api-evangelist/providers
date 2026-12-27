---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: 'Public register of the federally regulated financial institutions OSFI supervises, including every federally regulated insurer with its Authorized Insurance Classes, FI industry group, trade name and '
  name: OSFI Who We Regulate Register
  slug: osfi-who-we-regulate-register
- description: Publicly disclosable regulatory returns filed by federally regulated life insurance companies — LCA/LCQ (LICAT capital), LF1 Life Core Financial Statement Return, LF2 Life Supervisory Quarterly Return
  name: OSFI Life Insurance Companies Financial Data
  slug: osfi-life-insurance-financial-data
- description: Publicly disclosable regulatory returns filed by federally regulated property and casualty insurers and mortgage insurers — PC1 P&C Core Financial Statement Return, PC2/PC3 supervisory returns, PC4 Mi
  name: OSFI Property and Casualty Companies Financial Data
  slug: osfi-property-casualty-financial-data
- description: 'Publicly disclosable regulatory returns filed by federally regulated fraternal benefit societies — the LICAT (LCA/LCQ) and LF1/LF2/LF3 life-return series applied to Canada''s mutual-aid insurers, plus '
  name: OSFI Fraternal Benefit Societies Financial Data
  slug: osfi-fraternal-benefit-societies-financial-data
- description: 'Publicly disclosable regulatory returns filed by federally regulated banks — M4 Consolidated Balance Sheet, BA BASEL III Capital Adequacy Reporting (BCAR), E3 Return of Allowances for Expected Credit '
  name: OSFI Banks Financial Data
  slug: osfi-banks-financial-data
- description: 'Publicly disclosable regulatory returns filed by foreign bank branches operating in Canada — M4 Consolidated Balance Sheet, E3 Return of Allowances for Expected Credit Losses, K3 Supplementary Return '
  name: OSFI Foreign Bank Branches Financial Data
  slug: osfi-foreign-bank-branches-financial-data
- description: Publicly disclosable regulatory returns filed by federally regulated trust companies — M4 Consolidated Balance Sheet, BA BASEL III Capital Adequacy Reporting (BCAR), E3 Return of Allowances for Expect
  name: OSFI Trust Companies Financial Data
  slug: osfi-trust-companies-financial-data
- description: Publicly disclosable regulatory returns filed by federally regulated loan companies — M4 Consolidated Balance Sheet, BA BASEL III Capital Adequacy Reporting (BCAR), E3 Return of Allowances for Expecte
  name: OSFI Loan Companies Financial Data
  slug: osfi-loan-companies-financial-data
- description: Publicly disclosable regulatory returns filed by federally regulated cooperative retail associations — M4 Consolidated Balance Sheet, BA BASEL III Capital Adequacy Reporting (BCAR), E3 Return of Allow
  name: OSFI Retail Associations Financial Data
  slug: osfi-retail-associations-financial-data
- baseURL: http://demo.ckan.org
  baseurl_source: declared
  description: OSFI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: OSFI API
  slug: osfi-api
artifact_total: 41
common:
- group: commercial
  href: https://artifacts.apis.io/osfi/finops/osfi-finops.yml
  title: ''
  type: FinOps
  url: finops/osfi-finops.yml
- group: design
  href: https://artifacts.apis.io/osfi/rules/osfi-rules.yml
  title: ''
  type: Spectral
  url: rules/osfi-rules.yml
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-context.jsonld
- group: operate
  href: https://artifacts.apis.io/osfi/lifecycle/osfi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/osfi-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/osfi/hosts/osfi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/osfi-hosts.yml
- group: other
  href: https://artifacts.apis.io/osfi/vendors/osfi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/osfi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/osfi/security/osfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.osfi-bsif.gc.ca/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.osfi-bsif.gc.ca/en/data-forms
- group: docs
  title: ''
  type: Documentation
  url: https://www.osfi-bsif.gc.ca/en/guidance/guidance-library
- group: docs
  title: ''
  type: Documentation
  url: https://www.osfi-bsif.gc.ca/en/data-forms/reporting-returns/filing-financial-returns/financial-reporting-instructions
- group: docs
  title: ''
  type: Documentation
  url: https://www.osfi-bsif.gc.ca/en/data-forms/reporting-returns
- group: docs
  title: ''
  type: Documentation
  url: https://www.osfi-bsif.gc.ca/en/about-osfi/progress-our-initiatives/modernizing-we-collect-data-institutions
- group: start
  title: ''
  type: Portal
  url: https://connect-connexion.bank-banque-canada.ca/igw/apps/ami/portal/login
- group: other
  title: ''
  type: OpenData
  url: https://search.open.canada.ca/opendata/?owner_org=osfi-bsif
- group: company
  title: ''
  type: News
  url: https://www.osfi-bsif.gc.ca/en/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/office-of-the-superintendent-of-financial-institutions-of-canada
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/OSFICanada
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/OSFIBSIF
- group: start
  title: ''
  type: GettingStarted
  url: https://www.osfi-bsif.gc.ca/en/data-forms/open-government-osfi-financial-data/working-open-government-data
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ckan.org/en/2.10/api/index.html
- group: operate
  title: ''
  type: Support
  url: https://www.osfi-bsif.gc.ca/en/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.osfi-bsif.gc.ca/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.osfi-bsif.gc.ca/en/transparency/access-information-privacy
- group: commercial
  title: ''
  type: License
  url: https://open.canada.ca/en/open-government-licence-canada
- group: operate
  title: ''
  type: Roadmap
  url: https://www.osfi-bsif.gc.ca/en/about-osfi/progress-our-initiatives/modernizing-we-collect-data-institutions
- group: other
  title: ''
  type: Glossary
  url: https://www.osfi-bsif.gc.ca/en/data-forms/reporting-returns/filing-financial-returns/glossary-terms
- group: design
  href: https://artifacts.apis.io/osfi/vocabulary/osfi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osfi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/osfi/conventions/osfi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osfi-conventions.yml
- group: design
  href: https://artifacts.apis.io/osfi/errors/osfi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osfi-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/osfi/authentication/osfi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osfi-authentication.yml
- group: design
  href: https://artifacts.apis.io/osfi/lifecycle/osfi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/osfi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/osfi/changelog/osfi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/osfi-changelog.yml
- group: design
  href: https://artifacts.apis.io/osfi/conformance/osfi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osfi-conformance.yml
- group: design
  href: https://artifacts.apis.io/osfi/data-model/osfi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osfi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/osfi/mcp/osfi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/osfi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/osfi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/osfi/rate-limits/osfi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/osfi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/osfi/plans/osfi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osfi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-banks.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-banks.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-foreign-bank-branches.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-foreign-bank-branches.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-fraternal-benefit-societies.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-fraternal-benefit-societies.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-life-insurance.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-life-insurance.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-loan-companies.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-loan-companies.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-property-casualty.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-property-casualty.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-retail-associations.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-retail-associations.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-trust-companies.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-trust-companies.jsonld
- group: design
  href: https://artifacts.apis.io/osfi/json-ld/osfi-who-we-regulate.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osfi-who-we-regulate.jsonld
- group: docs
  href: https://artifacts.apis.io/osfi/json-schema/osfi-financial-return-datapoint-monthly.json
  title: ''
  type: JSONSchema
  url: json-schema/osfi-financial-return-datapoint-monthly.json
- group: docs
  href: https://artifacts.apis.io/osfi/json-schema/osfi-financial-return-datapoint.json
  title: ''
  type: JSONSchema
  url: json-schema/osfi-financial-return-datapoint.json
- group: docs
  href: https://artifacts.apis.io/osfi/json-schema/osfi-who-we-regulate-financial-institutions.json
  title: ''
  type: JSONSchema
  url: json-schema/osfi-who-we-regulate-financial-institutions.json
- group: docs
  href: https://artifacts.apis.io/osfi/json-schema/osfi-who-we-regulate-private-pension-plans.json
  title: ''
  type: JSONSchema
  url: json-schema/osfi-who-we-regulate-private-pension-plans.json
- group: build
  href: https://artifacts.apis.io/osfi/examples/osfi-datastore-search-banks-bcar-example.json
  title: ''
  type: Examples
  url: examples/osfi-datastore-search-banks-bcar-example.json
- group: build
  href: https://artifacts.apis.io/osfi/examples/osfi-datastore-search-life-lf1-example.json
  title: ''
  type: Examples
  url: examples/osfi-datastore-search-life-lf1-example.json
- group: build
  href: https://artifacts.apis.io/osfi/examples/osfi-datastore-search-not-found-example.json
  title: ''
  type: Examples
  url: examples/osfi-datastore-search-not-found-example.json
- group: build
  href: https://artifacts.apis.io/osfi/examples/osfi-datastore-search-pc1-example.json
  title: ''
  type: Examples
  url: examples/osfi-datastore-search-pc1-example.json
- group: build
  href: https://artifacts.apis.io/osfi/examples/osfi-datastore-search-who-we-regulate-example.json
  title: ''
  type: Examples
  url: examples/osfi-datastore-search-who-we-regulate-example.json
- group: build
  href: https://artifacts.apis.io/osfi/examples/osfi-package-search-example.json
  title: ''
  type: Examples
  url: examples/osfi-package-search-example.json
- group: commercial
  href: https://artifacts.apis.io/osfi/terms/osfi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/osfi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/osfi/privacy/osfi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/osfi-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/osfi/data-license/osfi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/osfi-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.osfi-bsif.gc.ca/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-25'
description: 'The Office of the Superintendent of Financial Institutions (OSFI / BSIF) is Canada''s federal prudential regulator, supervising federally regulated banks, trust and loan companies, insurers and private pension plans for solvency and capital adequacy. On the insurance side it supervises life insurers, property and casualty insurers, mortgage insurers and fraternal benefit societies, issuing the LICAT, MCT and BAAT capital guidelines and collecting the LF1/LF2/LF3, PC1-PC4 and MI regulatory returns. It does not regulate market conduct; that sits with the provinces (FSRA in Ontario, AMF in Quebec). OSFI publishes no first-party developer portal or OpenAPI. Its machine-readable surface is its regulatory financial data (FINDAT) and the "Who we regulate" register, published as datastore-active datasets on Canada''s Open Government portal and readable anonymously through the CKAN 3 Action API (datastore_search), with a step-by-step API usage guide PDF shipped alongside each dataset.
  The filing side (the Regulatory Reporting System) is institution-gated behind a Bank of Canada Connect login. The rest is a documentation-and-rulebook corpus: the guidance library and the financial reporting instructions.'
examples:
- key_count: 5
  name: OSFI Datastore Search Banks Bcar Example
  slug: osfi-datastore-search-banks-bcar-example
- key_count: 5
  name: OSFI Datastore Search Life Lf1 Example
  slug: osfi-datastore-search-life-lf1-example
- key_count: 5
  name: OSFI Datastore Search Not Found Example
  slug: osfi-datastore-search-not-found-example
- key_count: 5
  name: OSFI Datastore Search Pc1 Example
  slug: osfi-datastore-search-pc1-example
- key_count: 5
  name: OSFI Datastore Search Who We Regulate Example
  slug: osfi-datastore-search-who-we-regulate-example
- key_count: 5
  name: OSFI Package Search Example
  slug: osfi-package-search-example
finops:
- has_sources: true
  method: derived
  name: OSFI Finops
  primary_unit: ''
  service_category: ''
  slug: osfi-finops
  template: true
image: https://www.osfi-bsif.gc.ca/themes/custom/osfi_wxt/logo.svg
json_schemas:
- name: OSFI FINDAT regulatory-return data point (calendar-month return series)
  property_count: 16
  slug: osfi-financial-return-datapoint-monthly
- name: OSFI FINDAT regulatory-return data point (fiscal-quarter return series)
  property_count: 17
  slug: osfi-financial-return-datapoint
- name: GetApiSearchDatasetResponse
  property_count: 1
  slug: osfi-get-api-search-dataset-response
- name: GetApi3ActionGroupListResponse
  property_count: 3
  slug: osfi-get-api3-action-group-list-response
- name: OSFI Who We Regulate — federally regulated financial institution record
  property_count: 14
  slug: osfi-who-we-regulate-financial-institutions
- name: OSFI Who We Regulate — federally regulated private pension plan record
  property_count: 8
  slug: osfi-who-we-regulate-private-pension-plans
jsonld:
- class_count: 0
  name: Osfi Banks Context
  property_count: 0
  slug: osfi-banks
- class_count: 2
  name: Osfi Context
  property_count: 4
  slug: osfi-context
- class_count: 0
  name: Osfi Foreign Bank Branches Context
  property_count: 0
  slug: osfi-foreign-bank-branches
- class_count: 0
  name: Osfi Fraternal Benefit Societies Context
  property_count: 0
  slug: osfi-fraternal-benefit-societies
- class_count: 0
  name: Osfi Life Insurance Context
  property_count: 0
  slug: osfi-life-insurance
- class_count: 0
  name: Osfi Loan Companies Context
  property_count: 0
  slug: osfi-loan-companies
- class_count: 0
  name: Osfi Property Casualty Context
  property_count: 0
  slug: osfi-property-casualty
- class_count: 0
  name: Osfi Retail Associations Context
  property_count: 0
  slug: osfi-retail-associations
- class_count: 0
  name: Osfi Trust Companies Context
  property_count: 0
  slug: osfi-trust-companies
- class_count: 0
  name: Osfi Who We Regulate Context
  property_count: 0
  slug: osfi-who-we-regulate
layout: provider
modified: '2026-12-24'
name: OSFI
nav: Providers
network: true
overview: 'OSFI is listed with 10 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Regulator, Life Insurance, and Property and Casualty.


  The OSFI catalog on APIs.io includes 10 JSON-LD contexts and 1 Spectral governance ruleset.


  OSFI''s developer surface includes documentation, developer portal, product news, YouTube channel, getting-started guide, API reference, support, and 54 more developer resources.'
plans:
- name: OSFI Plans Pricing
  plan_count: 1
  slug: osfi-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: OSFI Rate Limits
  slug: osfi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: OSFI API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: osfi-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    base: 46.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.47
  coverage:
    artifact_dirs: 37
    catalog_earned: 79.5
    catalog_earned_first_party: 21.0
    catalog_gap: 35.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 44.7
    contract_governance: 47.0
    contract_quality: 27.0
    developer_ergonomics: 55.2
    discoverability: 80.4
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/osfi/osfi-2026-08-07T191000.png
security:
- kind: authentication
  name: OSFI Authentication
  slug: osfi-authentication
  summary_line: none/portal-login · 2 schemes
- kind: domain-security
  name: OSFI Domain Security
  slug: osfi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: discover-osfi-data-surface
  slug: osfi-discover-osfi-data-surface
  url: https://artifacts.apis.io/osfi/skills/osfi-discover-osfi-data-surface.md
- name: look-up-a-regulated-institution
  slug: osfi-look-up-a-regulated-institution
  url: https://artifacts.apis.io/osfi/skills/osfi-look-up-a-regulated-institution.md
- name: pull-a-regulatory-return-series
  slug: osfi-pull-a-regulatory-return-series
  url: https://artifacts.apis.io/osfi/skills/osfi-pull-a-regulatory-return-series.md
slug: osfi
tags:
- Insurance
- Canada
- Regulator
- Life Insurance
- Property and Casualty
- Financial Regulation
- Prudential Supervision
- Open Data
- Risk Data
- Market Infrastructure
- Banking
- Basel III
- Capital Adequacy
- Regulatory Reporting
- Pensions
website: https://www.osfi-bsif.gc.ca/en
---
