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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://tracera.com
- group: company
  title: ''
  type: Blog
  url: https://tracera.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tracera.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://tracera.com/community/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/esg-flo
- group: start
  title: ''
  type: SignUp
  url: https://tracera.com/demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/esg-flo/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@esgflo
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ESG_Flo
- group: auth
  href: https://artifacts.apis.io/tracera/conformance/tracera-conformance.yml
  title: ''
  type: Compliance
  url: conformance/tracera-conformance.yml
- group: design
  href: https://artifacts.apis.io/tracera/conformance/tracera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tracera-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tracera/well-known/tracera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tracera-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tracera/llms/tracera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracera-llms.txt
- group: auth
  href: https://artifacts.apis.io/tracera/security/tracera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracera-domain-security.yml
created: '2026-07-17'
description: Tracera (formerly ESG Flo) is an AI-powered corporate sustainability and ESG data platform that automates the collection, verification, auditing, and reporting of sustainability data with finance-grade accuracy and traceability. The platform extracts audit-ready metrics from raw data across PDFs, spreadsheets, and ERP systems for 900+ metrics, supports reporting frameworks including CSRD, SEC, GRI, and CDP, and serves Fortune 2000 enterprises across manufacturing, real estate, construction, retail, technology, and healthcare (customers include EnerSys, La-Z-Boy, Sauder Woodworking, and Putzmeister). Founded in 2022 and based in New York, Tracera raised a $12M Series A in April 2025 led by Foundry with Rho Ignition, Tola Capital, and Contour Venture Partners ($17.25M total). Enrichment probing found no public developer API, developer portal, SDKs, or event surface; the website is bot-gated by a SiteGround captcha.
image: https://tracera.com/wp-content/uploads/2025/01/cropped-tracera-favicon-192x192.png
layout: provider
modified: '2026-07-21'
name: Tracera
nav: Providers
network: true
overview: 'Tracera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Sustainability, ESG, and Carbon Accounting.


  Tracera''s developer surface includes engineering blog, support, signup flow, YouTube channel, and 10 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tracera/tracera-2026-09-02T164030.png
security:
- kind: domain-security
  name: Tracera Domain Security
  slug: tracera-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tracera
tags:
- Company
- Climate
- Sustainability
- ESG
- Carbon Accounting
- ESG Reporting
- Regulatory Compliance
- Data Collection
- Artificial Intelligence
website: https://tracera.com
---
