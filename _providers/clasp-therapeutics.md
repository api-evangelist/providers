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
  href: https://artifacts.apis.io/clasp-therapeutics/security/clasp-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clasp-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clasp-therapeutics/llms/clasp-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clasp-therapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.clasptx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.clasptx.com/press-release-publications
- group: company
  title: ''
  type: BlogRSS
  url: https://www.clasptx.com/press-release-publications?format=rss
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clasptx.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clasp-therapeutics/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/clasp-therapeutics-stock
- group: other
  href: https://artifacts.apis.io/clasp-therapeutics/privacy/clasp-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clasp-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-08-09'
  detail: Clasp Therapeutics is a clinical-stage biotech whose product is a T cell engager drug candidate in a Phase 1 trial; its 41-URL Squarespace sitemap contains only leadership, founders, board, press-release and privacy-policy pages, and no api./developer./docs. subdomain resolves in DNS.
  evidence:
  - status: 200
    url: https://www.clasptx.com/sitemap.xml
  - status: 404
    url: https://www.clasptx.com/openapi.json
  - status: 404
    url: https://www.clasptx.com/developers
  - status: 404
    url: https://www.clasptx.com/graphql
  - status: 404
    url: https://www.clasptx.com/llms.txt
  - status: 404
    url: https://www.clasptx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.clasptx.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: Clasp Therapeutics, Inc. is a clinical-stage precision immuno-oncology company developing next-generation T cell engagers (TCEs) built on its proprietary pHLAre platform, which redirects T cells to mutant peptides — such as p53 R175H and mutant KRAS — presented by specific HLA molecules on the surface of tumor cells. The approach is intended to yield off-the-shelf, antibody-like medicines that hit common oncogenic driver mutations with tumor-exclusive specificity. Its lead candidate CLSP-1025 (p53 R175H / HLA-A*02:01) is in the Phase 1 GUARDIAN-101 trial (NCT06778863), and CLSP-5282, a first-in-class KRas-directed TCE, was unveiled at AACR 2026. Founded on research from Bert Vogelstein, Drew Pardoll and colleagues at Johns Hopkins, the company launched in March 2024 with $150 million led by Catalio Capital Management, Third Rock Ventures and Novo Holdings, and operates from Cambridge, Massachusetts and Rockville, Maryland. Clasp Therapeutics is a therapeutics developer and publishes
  no public API, developer program, SDK, or machine-readable specification.
image: http://static1.squarespace.com/static/65d6268f8ea1f7001e49412c/t/65dea444ac80a07c1b522dbc/1709089860325/Clasp-logo-white-RGB.png?format=1500w
layout: provider
modified: '2026-08-09'
name: Clasp Therapeutics
nav: Providers
network: true
overview: 'Clasp Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immuno-Oncology, Oncology, and Therapeutics.


  Clasp Therapeutics'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clasp-therapeutics/clasp-therapeutics-2026-09-02T145102.png
security:
- kind: domain-security
  name: Clasp Therapeutics Domain Security
  slug: clasp-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clasp-therapeutics
tags:
- Company
- Biotechnology
- Immuno-Oncology
- Oncology
- Therapeutics
- T-Cell Engagers
- Precision Medicine
- Clinical Stage
- Life Sciences
website: https://www.clasptx.com/
---
