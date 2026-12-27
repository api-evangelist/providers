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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.faks.co
- group: company
  title: ''
  type: Blog
  url: https://www.faks.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.faks.co/tarifs
- group: start
  title: ''
  type: Login
  url: https://web.faks.co/login/phone_number
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.faks.co/conditions-generales-de-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.faks.co/politique-de-confidentialite
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/faks-co
- group: auth
  href: https://artifacts.apis.io/faks/security/faks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faks-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/faks/llms/faks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faks-llms.txt
- group: commercial
  href: https://artifacts.apis.io/faks/terms/faks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/faks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/faks/privacy/faks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/faks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/faks/eligibility/faks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/faks-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/faks/data-license/faks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/faks-data-license.yml
created: '2026-07-17'
description: Faks is a French SaaS platform that digitizes and streamlines the commercial relationships across the pharmacy ecosystem. It gives pharmacies, pharmacy groups (groupements), and laboratories a single place to manage supplier relationships, commercial claims and disputes (litiges), expired and returnable product handling, promotions, and sell-in / sell-out performance. Faks connects to pharmacy management systems (LGO), purchasing platforms, and accounting tools through its Konnect integrations to automate what has traditionally been manual, paper, and email-driven work between the ~18,000 pharmacies, ~100 groups, and ~500 laboratories it targets in France. The company is backed by Seedcamp. Faks does not currently publish a public developer API, OpenAPI, or developer portal; this profile captures its public identity and the enrichment surfaces that could be probed.
image: https://cdn.prod.website-files.com/690dd3681ea7f690233bbae9/695bc91a2b2800a4edc69cde_Logo%20faks.png
layout: provider
modified: '2026-07-19'
name: Faks
nav: Providers
network: true
overview: 'Faks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmacy, Healthcare, Supplier Management, and Pharma.


  Faks'' developer surface includes engineering blog, pricing, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/faks/faks-2026-07-25T214200.png
security:
- kind: domain-security
  name: Faks Domain Security
  slug: faks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: faks
tags:
- Company
- Pharmacy
- Healthcare
- Supplier Management
- Pharma
- Software-as-a-Service
- France
- Procurement
website: https://www.faks.co
---
