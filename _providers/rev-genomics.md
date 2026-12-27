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
- group: other
  href: https://artifacts.apis.io/rev-genomics/hosts/rev-genomics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rev-genomics-hosts.yml
- group: other
  href: https://artifacts.apis.io/rev-genomics/vendors/rev-genomics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rev-genomics-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.revgenomics.com/blog
- group: auth
  href: https://artifacts.apis.io/rev-genomics/security/rev-genomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rev-genomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.revgenomics.com
coverage:
  checked: '2026-12-23'
  detail: Rev Genomics is a Squarespace-hosted plant biotechnology site (cultivar licensing, tissue culture, genomics services sold via sales@revgenomics.com) with no developer docs, no llms.txt, no spec on www or api.revgenomics.com (which does not resolve), and an empty RevGenomics GitHub org.
  evidence:
  - status: 200
    url: https://www.revgenomics.com
  - status: 200
    url: https://www.revgenomics.com/sitemap.xml
  - status: 404
    url: https://www.revgenomics.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rev Genomics is an Oakland, California plant biotechnology company backed by Y Combinator (S2017) that develops and licenses high-value crop cultivars and related intellectual property. It uses whole genome selection, advanced tissue culture, molecular genetics, in-house metabolite analytics and a proprietary genomics data pipeline, and offers breeders, cultivators and seed banks molecular fingerprinting of strains and seeds. It publishes no public API or developer program.
image: http://static1.squarespace.com/static/5bca2c497d0c91050ec20b36/t/5beb6c450ebbe85109ee2cc2/1542155334650/rev_logo_fb_360x360.png?format=1500w
layout: provider
modified: '2026-12-23'
name: Rev Genomics
nav: Providers
network: true
overview: 'Rev Genomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Agriculture, Genomics, and Plant Breeding.


  Rev Genomics'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.35
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rev Genomics Domain Security
  slug: rev-genomics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rev-genomics
tags:
- Company
- Biotechnology
- Agriculture
- Genomics
- Plant Breeding
- Bioinformatics
website: https://www.revgenomics.com
---
