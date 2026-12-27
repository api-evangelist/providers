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
  url: https://www.emidat.com
- group: company
  title: ''
  type: Blog
  url: https://www.emidat.com/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emidat.com/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.emidat.com/imprint
- group: start
  title: ''
  type: Login
  url: https://app.emidat.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.emidat.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emidat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emidat
- group: auth
  href: https://artifacts.apis.io/emidat/security/emidat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emidat-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/emidat/llms/emidat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emidat-llms.txt
- group: other
  href: https://artifacts.apis.io/emidat/privacy/emidat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emidat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emidat/compliance/emidat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/emidat-compliance.yml
created: '2026-07-17'
description: Emidat GmbH is a Munich-based climate technology company building product intelligence infrastructure for the construction industry. Its SaaS platform lets construction material manufacturers create verified Environmental Product Declarations (EPDs), run Life Cycle Assessments (LCAs), and produce Digital Product Passports (DPPs) at scale. Emidat ingests plant, ERP, and energy-management data through integrations, performs intelligent data matching, and generates ISO-compliant, verified EPDs in as little as a day rather than the typical six to twelve months. The platform also surfaces environmental-impact hotspots so manufacturers can find emission-reduction opportunities and turn sustainability data into business value. Related tools include the public EPD Database and Emidat Atlas.
image: https://cdn.prod.website-files.com/65f1055550447ddfb48017f1/68f9175c8f36c5e3210f7b27_12.png
layout: provider
modified: '2026-07-19'
name: Emidat
nav: Providers
network: true
overview: 'Emidat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Sustainability, Environmental Product Declaration, and EPD.


  Emidat''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emidat/emidat-2026-07-25T213238.png
security:
- kind: domain-security
  name: Emidat Domain Security
  slug: emidat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emidat
tags:
- Company
- Construction
- Sustainability
- Environmental Product Declaration
- EPD
- Life Cycle Assessment
- Digital Product Passport
- Carbon
- Climate
- Building Materials
website: https://www.emidat.com
---
