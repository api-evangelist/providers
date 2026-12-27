---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/athos-therapeutics/security/athos-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athos-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://athostx.com/
- group: company
  title: ''
  type: Blog
  url: https://athostx.com/news-posts/
- group: company
  title: ''
  type: BlogRSS
  url: https://athostx.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://athostx.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://athostx.com/careers/
- group: other
  title: ''
  type: Team
  url: https://athostx.com/ourteam/
- group: other
  title: ''
  type: Product
  url: https://chironailabs.com/our-products
- group: other
  title: ''
  type: Company
  url: https://chironailabs.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/athostx
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/athostx
coverage:
  checked: '2026-08-06'
  detail: Athos is a clinical-stage biotech whose only software product, the Chiron AI Labs omics suite (formerly AthosOmics.AI), is marketed explicitly as "no-code" and is pre-launch behind a demo-waitlist email form; the eight-page athostx.com sitemap contains no developer, docs or API page and every well-known/spec path on both hosts returns 404.
  evidence:
  - status: 200
    url: https://athostx.com/page-sitemap.xml
  - status: 404
    url: https://athostx.com/openapi.json
  - status: 404
    url: https://athostx.com/.well-known/agent-card.json
  - status: 404
    url: https://chironailabs.com/openapi.json
  - status: 404
    url: https://chironailabs.com/llms.txt
  - status: 0
    url: https://api.athostx.com/
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Athos Therapeutics is a clinical-stage biopharmaceutical company in Torrance, California developing precision small-molecule therapeutics for autoimmune and chronic inflammatory diseases, led by co-founder and CEO Dr. Dimitrios Iliopoulos. Its AI/ML discovery platform integrates multi-omic patient data — genomics, transcriptomics, proteomics, epigenomics, metabolomics and microbiomics — collected with global hospital systems to identify novel drug and gene targets, and produced ATH-063, an AI-generated G9A methyltransferase inhibitor advancing in inflammatory bowel disease. The computational side of the business is commercialized through Chiron AI Labs (formerly AthosOmics.AI), a deliberately no-code omics analysis SaaS suite (Athos-Multi, Athos-T, Athos-P, Athos-G, Athos-PM) that is pre-launch and gated behind a demo waitlist. Athos publishes no public API, developer portal, SDK or machine-readable specification.
image: https://athostx.com/wp-content/uploads/2020/04/athos-favicon.jpg
layout: provider
modified: '2026-08-06'
name: Athos Therapeutics
nav: Providers
network: true
overview: 'Athos Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Drug Discovery.


  Athos Therapeutics'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 6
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
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/athos-therapeutics/athos-therapeutics-2026-08-07T161842.png
security:
- kind: domain-security
  name: Athos Therapeutics Domain Security
  slug: athos-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: athos-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Drug Discovery
- Artificial Intelligence
- Machine Learning
- Genomics
- Precision Medicine
- Health
website: https://athostx.com/
---
