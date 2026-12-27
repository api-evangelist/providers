---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/novaflow/plans/novaflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novaflow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/novaflow/hosts/novaflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/novaflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/novaflow/integrations/novaflow-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/novaflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/novaflow/vendors/novaflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/novaflow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/novaflow/security/novaflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novaflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novaflow.ai
- group: company
  title: ''
  type: Blog
  url: https://www.novaflow.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.novaflow.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novaflow.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novaflow.ai/terms
coverage:
  checked: '2026-12-25'
  detail: Novaflow ships an end-user SaaS product for biology labs; the published Free/Pro/Max 20x/Enterprise plans sell notebook-and-report usage (R/Python code, cited reports, scientific workflow) and name no API, SDK, webhook or developer tier, and no developer, docs, API or integrations page is linked from the site; api.novaflow.ai does not resolve and app.novaflow.ai is the customer app (503 to anonymous).
  evidence:
  - status: 200
    url: https://www.novaflow.ai/pricing
  - status: 404
    url: https://www.novaflow.ai/docs
  - status: 404
    url: https://www.novaflow.ai/developers
  - status: 404
    url: https://www.novaflow.ai/api
  - status: 503
    url: https://app.novaflow.ai
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: NovaFlow is an AI data analyst for biology labs that automates computational biology workflows end-to-end — from raw sequencing and imaging data through quality control, normalization, differential expression, trajectory analysis, and publication-ready figures. The Y Combinator-backed platform pairs agentic pipeline execution with a natural-language interface, covers assays spanning scRNA-seq, bulk RNA-seq, ATAC/ChIP-seq, spatial omics, multi-omics, cheminformatics, and protein folding, and can run inside a lab's own on-prem, HPC, or cloud environment so research data never leaves the institution.
image: https://www.novaflow.ai/hero/dna-hero-new.jpg
layout: provider
modified: '2026-12-25'
name: NovaFlow
nav: Providers
network: true
overview: 'NovaFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Bioinformatics, Computational Biology, and Data Analysis.


  NovaFlow''s developer surface includes engineering blog, pricing, and 8 more developer resources.'
plans:
- name: NovaFlow Plans Pricing
  plan_count: 4
  slug: novaflow-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NovaFlow Domain Security
  slug: novaflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novaflow
tags:
- Company
- Artificial Intelligence
- Bioinformatics
- Computational Biology
- Data Analysis
- Genomics
- Life Sciences
- Single Cell
- Spatial Omics
- Y Combinator
website: https://www.novaflow.ai
---
