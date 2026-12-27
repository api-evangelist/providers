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
- group: auth
  href: https://artifacts.apis.io/agomab-therapeutics/security/agomab-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agomab-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agomab.com/
- group: company
  title: ''
  type: About
  url: https://agomab.com/about_us/
- group: other
  title: ''
  type: Science
  url: https://agomab.com/growth_factor_biology/
- group: other
  title: ''
  type: Pipeline
  url: https://agomab.com/pipeline/
- group: company
  title: ''
  type: Blog
  url: https://agomab.com/news-events/
- group: company
  title: ''
  type: News
  url: https://agomab.com/news-events/
- group: operate
  title: ''
  type: Support
  url: https://agomab.com/contact_us/
- group: operate
  title: ''
  type: Contact
  url: https://agomab.com/contact_us/
- group: company
  title: ''
  type: Jobs
  url: https://agomab.com/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.agomab.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agomab.com/terms_of_use/
- group: commercial
  title: ''
  type: Legal
  url: https://agomab.com/legal/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agomab-therapeutics/
created: '2026-07-17'
description: 'Agomab Therapeutics is a clinical-stage biopharmaceutical company (Nasdaq: AGMB) developing novel disease-modifying therapies for fibro-inflammatory diseases, with an initial focus on chronic fibrotic indications of high unmet medical need such as Crohn''s disease and idiopathic pulmonary fibrosis. Building on deep expertise in growth factor biology, Agomab advances a pipeline of small-molecule and antibody candidates targeting the pathways that drive tissue fibrosis and inflammation. Headquartered in Belgium with operations across Europe and the United States, the company was surfaced as a portfolio company of Canaan Partners and added to the API Evangelist network. As a biopharmaceutical company it publishes a corporate and investor-relations web presence rather than a public developer API surface; this profile captures its identity and public web properties for the network catalog.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agomab-therapeutics.png
layout: provider
modified: '2026-07-17'
name: Agomab Therapeutics
nav: Providers
network: true
overview: 'Agomab Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Biotechnology, Therapeutics, and Fibrosis.


  Agomab Therapeutics'' developer surface includes engineering blog, product news, support, legal docs, and 10 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agomab-therapeutics/agomab-therapeutics-2026-07-25T195314.png
security:
- kind: domain-security
  name: Agomab Therapeutics Domain Security
  slug: agomab-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agomab-therapeutics
tags:
- Company
- Biopharmaceutical
- Biotechnology
- Therapeutics
- Fibrosis
- Healthcare
- Life Sciences
- Drug Development
website: https://agomab.com/
---
