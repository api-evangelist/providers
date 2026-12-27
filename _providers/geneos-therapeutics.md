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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.geneostx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geneostx.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.geneostx.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.geneostx.com/press-releases/
- group: auth
  href: https://artifacts.apis.io/geneos-therapeutics/security/geneos-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geneos-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/geneos-therapeutics/llms/geneos-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geneos-therapeutics-llms.txt
- group: other
  href: https://artifacts.apis.io/geneos-therapeutics/privacy/geneos-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/geneos-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-08-16'
  detail: Geneos Therapeutics is a Phase 2b clinical-stage cancer-immunotherapy developer whose product is a DNA plasmid drug, not software; its six-page WordPress corporate site has no developer, API or technology-integration section at all, api/docs/developer(s)/portal subdomains of geneostx.com do not resolve (NXDOMAIN), there is no GitHub organization and no package in npm or PyPI, and every contract-discovery and /.well-known/ path probed returned 404.
  evidence:
  - status: 404
    url: https://www.geneostx.com/openapi.json
  - status: 404
    url: https://www.geneostx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.geneostx.com/api
  - status: 404
    url: https://api.github.com/orgs/geneostx
  - status: 200
    url: https://www.geneostx.com/sitemap_index.xml
  reason: not-a-software-company
  state: none
created: '2026-08-16'
description: 'Geneos Therapeutics is a clinical-stage (Phase 2b) biotherapeutics company in Philadelphia, Pennsylvania developing DNA-based personalized immunotherapies for cancer (PICs). Its GT-EPIC neoantigen-targeting platform sequences a patient''s tumor, identifies the targetable neoantigens, and encodes up to roughly 40 of them into a synthetic DNA plasmid drug product delivered intradermally alongside a plasmid-encoded IL-12 adjuvant and CELLECTRA electroporation. Geneos was spun out of Inovio Pharmaceuticals and licenses that immunotherapy platform exclusively; it has run clinical work in hepatocellular carcinoma (HCC) and glioblastoma (GBM) and is advancing toward a Phase 2b HCC trial. Geneos is a therapeutics developer, not a software vendor: it publishes no public API, SDK, developer portal or machine-readable contract of any kind.'
image: https://www.geneostx.com/wp-content/uploads/2021/09/logo-color.svg
layout: provider
modified: '2026-08-16'
name: Geneos Therapeutics
nav: Providers
network: true
overview: 'Geneos Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Immunotherapy, and Oncology.


  Geneos Therapeutics'' developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geneos-therapeutics/geneos-therapeutics-2026-09-02T145551.png
security:
- kind: domain-security
  name: Geneos Therapeutics Domain Security
  slug: geneos-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: geneos-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Immunotherapy
- Oncology
- Precision Medicine
- Clinical Stage
- Life Sciences
website: https://www.geneostx.com/
---
