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
- group: company
  title: ''
  type: Website
  url: https://levitasbio.com/
- group: company
  title: ''
  type: Blog
  url: https://levitasbio.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://levitasbio.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://levitasbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://levitasbio.com/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/levitasbio/llms/levitasbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/levitasbio-llms.txt
- group: auth
  href: https://artifacts.apis.io/levitasbio/security/levitasbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levitasbio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/levitasbio/plans/levitasbio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/levitasbio-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/levitasbio/packages/levitasbio-packages.yml
  title: ''
  type: Packages
  url: packages/levitasbio-packages.yml
- group: commercial
  href: https://artifacts.apis.io/levitasbio/terms/levitasbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/levitasbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/levitasbio/privacy/levitasbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/levitasbio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/levitasbio/eligibility/levitasbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/levitasbio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/levitasbio/data-license/levitasbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/levitasbio-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: LevitasBio is a benchtop cell-separation instrument maker whose only software, LeviMetrics, ships on the LeviCell EOS itself; the whole levitasbio.com WordPress site has no developer, API, docs or portal page in its sitemap, api./developer./docs.levitasbio.com do not resolve, and every contract probe (openapi.json, llms.txt, graphql, MCP, agent card, /.well-known/*) returned 404 on the only host that exists.
  evidence:
  - status: 404
    url: https://levitasbio.com/openapi.json
  - status: 404
    url: https://levitasbio.com/llms.txt
  - status: 404
    url: https://levitasbio.com/.well-known/api-catalog
  - status: 404
    url: https://levitasbio.com/.well-known/agent-card.json
  - status: 200
    url: https://levitasbio.com/page-sitemap.xml
  - status: 200
    url: https://api.github.com/search/users?q=levitasbio
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: LevitasBio is a Menlo Park, California life-science instrumentation company, founded in 2017, that commercializes magnetic levitation technology developed at Stanford and Harvard for label-free separation and characterization of living cells. Its LeviCell family of benchtop instruments (LeviCell 1.0, LeviCell Access 1.0, LeviCell EOS and the high-throughput LeviCell 96) suspends cells in three-dimensional space and separates viable cells from dead cells and debris without antibodies, beads or other labels. The platform is surrounded by LeviPrep tissue dissociation and nuclei extraction kits, the Nuvo automated tissue prep system, LeviSelect untouched depletion kits (tissue RBC, immune cell, mouse myelin, cell debris) and LeviMetrics, an AI-based analysis software layer that reads bright-field and fluorescence imagery captured during a run to characterize the sample. Customers use the platform for viable cell enrichment, single-cell genomics, cancer profiling and 3D culture/organoid
  workflows. LevitasBio sells instruments and consumables through a direct and distributor channel and, as of this profiling pass, publishes no public developer program, API, SDK or machine-readable interface contract.
image: https://levitasbio.com/wp-content/uploads/2024/01/Levitas-Fallback-for-Social-Share-Images.png
layout: provider
modified: '2026-08-25'
name: LevitasBio
nav: Providers
network: true
overview: 'LevitasBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Laboratory Instruments, and Cell Separation.


  LevitasBio''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: LevitasBio Plans Pricing
  plan_count: 0
  slug: levitasbio-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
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
screenshot: https://apis.io/screenshots/levitasbio/levitasbio-2026-09-02T150247.png
security:
- kind: domain-security
  name: LevitasBio Domain Security
  slug: levitasbio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: levitasbio
tags:
- Company
- Life Sciences
- Biotechnology
- Laboratory Instruments
- Cell Separation
- Single-Cell Genomics
- Scientific Software
- Research Tools
website: https://levitasbio.com/
---
