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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/tredence/security/tredence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tredence-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tredence/llms/tredence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tredence-llms.txt
- group: agent
  href: https://artifacts.apis.io/tredence/well-known/tredence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tredence-well-known.yml
- group: design
  href: https://artifacts.apis.io/tredence/conformance/tredence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tredence-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tredence/security/tredence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tredence-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.tredence.com/certifications
- group: company
  title: ''
  type: Website
  url: https://www.tredence.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tredence.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.tredence.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tredence.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tredence.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tredenceofficial
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/tredence_stock/
- group: commercial
  href: https://artifacts.apis.io/tredence/terms/tredence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tredence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tredence/privacy/tredence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tredence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tredence/compliance/tredence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tredence-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/tredence/data-license/tredence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tredence-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Tredence sells data-science and AI work as consulting engagements plus tenant-deployed accelerators (Sancus, MLWorks, RAPID, Customer Cosmos), so there is nothing to integrate with from outside — developer.tredence.com, api.tredence.com and docs.tredence.com do not resolve at all, and none of the 862 URLs in the company sitemap is a developer, API or reference page.
  evidence:
  - status: 0
    url: https://api.tredence.com/
  - status: 0
    url: https://developer.tredence.com/
  - status: 404
    url: https://www.tredence.com/openapi.json
  - status: 200
    url: https://www.tredence.com/sitemap.xml
  - status: 200
    url: https://www.tredence.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: 'Tredence is a global data science and AI solutions company headquartered in San Jose, California, founded in 2013 by Shub Bhowmick, Sumit Mehra and Shashank Dubey. The firm positions itself around the "last-mile problem in AI" — the gap between insight creation and value realization — and delivers agentic AI, generative AI, data engineering, data science, MLOps, LLMOps, data modernization, supply-chain and customer-experience analytics as consulting engagements backed by named accelerators and platforms including RAPID (agentic process automation), Sancus (AI-led data quality and master data management), MLWorks (industrial MLOps), Customer Cosmos, Supply Chain Control Tower, Revenue Growth Management, On-Shelf Availability, Test and Learn Platform and UnityGO. It serves retail, CPG, healthcare, life sciences, banking/financial services/insurance, telco/media/tech, travel and hospitality, and industrials, with delivery centers across North America, Europe and Asia. Tredence
  publishes an authored llms.txt for AI agents and an ISO 27001:2022 / ISO 27701:2019 / SOC 2 Type 2 certifications page, but does not operate a public developer program: no developer portal, API reference, machine-readable specification or first-party SDK is published on any Tredence host.'
image: https://www.tredence.com/assets/Tredence_logo.png
layout: provider
modified: '2026-08-05'
name: Tredence
nav: Providers
network: true
overview: 'Tredence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Science, Artificial Intelligence, Analytics, and Machine Learning.


  Tredence''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 15.1
      score: 19.7
      weight: 0.15
    base: 18.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tredence/tredence-2026-09-02T164200.png
security:
- kind: domain-security
  name: Tredence Domain Security
  slug: tredence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tredence Trust Center
  slug: tredence-trust-center
  summary_line: ISO 27001:2022, ISO 27701:2019, SOC 2 Type 2, ISO 27001:2013
slug: tredence
tags:
- Company
- Data Science
- Artificial Intelligence
- Analytics
- Machine Learning
- Consulting
- Data Engineering
- MLOps
- AI Agents
- Supply Chain
website: https://www.tredence.com/
---
