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
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/InscriptaLabs/BioCantor/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/InscriptaLabs/BioCantor/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/InscriptaLabs/BioCantor/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/inscripta/security/inscripta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inscripta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inscripta.com/
- group: other
  title: ''
  type: Successor
  url: https://www.manusbio.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InscriptaLabs
- group: company
  title: ''
  type: Blog
  url: https://www.manusbio.com/insights-and-news
- group: operate
  title: ''
  type: Support
  url: https://www.manusbio.com/contact
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/inscripta_stock/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inscriptainc
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/InscriptaLabs/BioCantor
- group: build
  href: https://artifacts.apis.io/inscripta/packages/inscripta-packages.yml
  title: ''
  type: Packages
  url: packages/inscripta-packages.yml
- group: agent
  href: https://artifacts.apis.io/inscripta/llms/inscripta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inscripta-llms.txt
created: '2026-08-04'
description: Inscripta, Inc. was a Boulder, Colorado digital genome engineering company founded in 2015 that built the Onyx benchtop platform — an automated CRISPR instrument, consumables, assays and a cloud-based Inscripta Engineering Portal that let scientists design and track millions of precise single-cell genome edits in one experiment. It licensed the MAD7 nuclease, acquired Infinome Biosciences and Sestina Bio in 2023 to pivot toward sustainable biomanufacturing, and merged with Manus (Manus Bio) in April 2025 to form an end-to-end bioalternatives company. Inscripta publishes no public API, developer portal, or machine-readable specification; its only public developer artifact is BioCantor, an MIT-licensed Python genome-annotation library on PyPI and GitHub. inscripta.com now serves a single merger landing page pointing at manusbio.com.
image: https://cdn.prod.website-files.com/6536fe08e98c41581598326f/6682ee89aa355ed6e2dca105_Manus%20Social%20Image.png
layout: provider
modified: '2026-08-04'
name: Inscripta
nav: Providers
network: true
overview: 'Inscripta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Genome Engineering, Synthetic Biology, and CRISPR.


  Inscripta''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    - against: base
      contribution: 1.63
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 8.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inscripta/inscripta-2026-08-07T170716.png
security:
- kind: domain-security
  name: Inscripta Domain Security
  slug: inscripta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inscripta
tags:
- Company
- Biotechnology
- Genome Engineering
- Synthetic Biology
- CRISPR
- Life Sciences
- Bioinformatics
- Biomanufacturing
- Laboratory Instruments
website: https://www.inscripta.com/
---
