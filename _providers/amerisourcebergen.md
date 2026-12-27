---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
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
    auth_clarity: served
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
  score: 11.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: AmerisourceBergen (now Cencora) is one of the largest global pharmaceutical distributors, serving pharmaceutical manufacturers, healthcare providers, and patients worldwide. The company does not curre
  name: AmerisourceBergen Website
  slug: website
- description: Cencora operates an SAP API Business Hub Enterprise developer portal at api.cencora.com — DNS resolves to ab-cloud-foundry-prd.apibhubenterprise.cfapps.us21.hana.ondemand.com, and every request, on ev
  name: Cencora API Developer Portal
  slug: developer-portal
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/amerisourcebergen/plans/amerisourcebergen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amerisourcebergen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amerisourcebergen/rate-limits/amerisourcebergen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amerisourcebergen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amerisourcebergen/finops/amerisourcebergen-finops.yml
  title: ''
  type: FinOps
  url: finops/amerisourcebergen-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cencora.com/stories
- group: auth
  href: https://artifacts.apis.io/amerisourcebergen/security/amerisourcebergen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amerisourcebergen-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/amerisourcebergen/llms/amerisourcebergen-llms.txt
  title: Cencora llms.txt (provider-published)
  type: LLMsTxt
  url: llms/amerisourcebergen-llms.txt
- group: auth
  href: https://artifacts.apis.io/amerisourcebergen/authentication/amerisourcebergen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amerisourcebergen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/amerisourcebergen/scopes/amerisourcebergen-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/amerisourcebergen-scopes.yml
- group: design
  href: https://artifacts.apis.io/amerisourcebergen/conformance/amerisourcebergen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amerisourcebergen-conformance.yml
- group: auth
  href: https://artifacts.apis.io/amerisourcebergen/security/amerisourcebergen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amerisourcebergen-vulnerability-disclosure.yml
- group: auth
  title: Responsible Security Disclosure
  type: Security
  url: https://www.cencora.com/responsible-disclosure
- group: start
  title: Cencora API Developer Portal (gated)
  type: Portal
  url: https://api.cencora.com
- group: company
  title: ''
  type: Website
  url: https://www.cencora.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cencora.com/global-privacy-statement-overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cencora.com/global-terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.cencora.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cencoraglobal/
- group: other
  title: ''
  type: X
  url: https://x.com/CencoraGlobal
- group: commercial
  href: https://artifacts.apis.io/amerisourcebergen/terms/amerisourcebergen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amerisourcebergen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amerisourcebergen/eligibility/amerisourcebergen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amerisourcebergen-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/amerisourcebergen/data-license/amerisourcebergen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amerisourcebergen-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: Cencora runs a real SAP API Business Hub Enterprise developer portal at api.cencora.com, but every path on that host — including /openapi.json, /.well-known/* and a control path that cannot exist — returns the same 858-byte HTML shim redirecting to SAP XSUAA OAuth (client_id sb-dev-portal-xsuaa!b33), so no catalogue, reference or contract is readable without portal credentials Cencora publishes no way to request.
  evidence:
  - status: 200
    url: https://api.cencora.com/
  - status: 200
    url: https://api.cencora.com/openapi.json
  - status: 403
    url: https://developer.cencora.com/
  - status: 200
    url: https://www.cencora.com/llms.txt
  reason: partner-login
  state: gated
created: '2024-01-01'
description: AmerisourceBergen (now Cencora) fosters a positive impact on healthcare around the world by advancing the development and delivery of pharmaceuticals and healthcare products. The company provides pharmaceutical distribution, manufacturer solutions, provider solutions, and animal health solutions across 50+ countries through 1,300+ facilities.
features:
- description: U.S. and global distribution network supplying pharmaceutical products from manufacturers to healthcare providers including pharmacies, hospitals, and physician practices.
  name: Pharmaceutical Distribution
- description: End-to-end support for pharmaceutical manufacturers from drug research and clinical development through commercialization, patient access, and specialty logistics.
  name: Manufacturer Solutions
- description: Solutions for healthcare providers including pharmacies, hospitals, health systems, long-term care facilities, and specialty physician practices to optimize operations and patient care.
  name: Provider Solutions
- description: Distribution and solutions for veterinary and livestock pharmaceutical products through the MWI Animal Health business.
  name: Animal Health Solutions
- description: Programs addressing barriers to medication access and improving speed-to-therapy through pharmaceutical patient support services.
  name: Patient Access and Adherence
- description: Global distribution with specialized packaging, temperature-controlled storage, and customs expertise for specialty and rare disease therapies.
  name: Specialty Logistics and Warehousing
- description: Commercialization capabilities connecting manufacturers to health systems and patients for advanced cell and gene therapy products.
  name: Cell and Gene Therapy Access
- description: Education and support programs for accessing and building confidence in biosimilar therapies across the healthcare ecosystem.
  name: Biosimilar Support
finops:
- has_sources: true
  method: generated
  name: AmerisourceBergen Finops
  primary_unit: ''
  service_category: Pharmaceutical Distribution
  slug: amerisourcebergen-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amerisourcebergen.png
integrations:
- description: Independent pharmacy network providing purchasing programs, business solutions, and marketing support to community pharmacies.
  name: Good Neighbor Pharmacy Network
- description: Animal health distribution subsidiary providing veterinary products and solutions to veterinary practices and livestock operations.
  name: MWI Animal Health
- description: Consulting and market access affiliate providing healthcare analytics, reimbursement support, and market access strategies for manufacturers.
  name: Xcenda
layout: provider
modified: '2026-10-06'
name: AmerisourceBergen
nav: Providers
network: true
overview: 'AmerisourceBergen is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceutical Distribution, Healthcare, Drug Distribution, Manufacturer Solutions, and Provider Solutions.


  AmerisourceBergen''s developer surface includes engineering blog, authentication, developer portal, support, and 17 more developer resources.'
plans:
- name: AmerisourceBergen Plans Pricing
  plan_count: 0
  slug: amerisourcebergen-plans-pricing
press:
- date: ''
  title: Accenture and Salesforce Collaborate to Help Life ...
  url: https://newsroom.accenture.com/news/2023/accenture-and-salesforce-collaborate-to-help-life-sciences-companies-create-differentiation-with-data-and-ai
- date: ''
  title: WhizAI Closes New Round with Investment from Shanda ...
  url: https://www.businesswire.com/news/home/20221025005018/en/WhizAI-Closes-New-Round-with-Investment-from-Shanda-Group-and-AmerisourceBergen-Bringing-Total-Capital-Raised-to-%2421-Million
- date: ''
  title: AmerisourceBergen & TrakCel Launch Cell Therapy Tool
  url: https://www.cencora.com/newsroom/amerisourcebergen-and-trakcel-launch-integrated-platform-to-support-cgts
- date: ''
  title: AmerisourceBergen Reports Fiscal 2019 Second Quarter ...
  url: https://investor.amerisourcebergen.com/news/news-details/2019/AmerisourceBergen-Reports-Fiscal-2019-Second-Quarter-Results/default.aspx
- date: ''
  title: Artificial Intelligence at Cencora
  url: https://emerj.com/artificial-intelligence-at-cencora/
random_paper: 10
rate_limits:
- limit_count: 0
  name: AmerisourceBergen Rate Limits
  slug: amerisourcebergen-rate-limits
scopes:
- name: AmerisourceBergen Scopes
  scope_count: 6
  slug: amerisourcebergen-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 12.1
      score: 32.4
      weight: 0.15
    base: 20.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 23.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amerisourcebergen/amerisourcebergen-2026-06-20T171929.png
security:
- kind: authentication
  name: AmerisourceBergen Authentication
  slug: amerisourcebergen-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: AmerisourceBergen Domain Security
  slug: amerisourcebergen-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AmerisourceBergen Vulnerability Disclosure
  slug: amerisourcebergen-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: amerisourcebergen
tags:
- Pharmaceutical Distribution
- Healthcare
- Drug Distribution
- Manufacturer Solutions
- Provider Solutions
- Animal Health
- Life Sciences
- Fortune 100
use_cases:
- description: Support pharmaceutical manufacturers in launching new drugs to market with distribution, patient support, and market access services.
  name: Drug Commercialization
- description: Enable independent, retail, and specialty pharmacies to efficiently source products and optimize business performance.
  name: Pharmacy Operations
- description: Supply hospitals and health systems with pharmaceutical products, specialty drugs, and biosimilars reliably and efficiently.
  name: Hospital and Health System Supply
- description: Specialized distribution and patient support programs for rare and orphan disease therapies requiring complex handling.
  name: Rare Disease and Orphan Drug Distribution
- description: Manage international pharmaceutical supply chains with local presence in 50+ countries and expertise in regulatory compliance.
  name: Global Pharmaceutical Logistics
- description: Streamline drug development processes and minimize risk by providing clinical trial supply chain and distribution support.
  name: Clinical Trial Supply
website: https://www.cencora.com
---
