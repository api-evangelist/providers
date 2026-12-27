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
  href: https://artifacts.apis.io/biotheryx/security/biotheryx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biotheryx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/biotheryx/llms/biotheryx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biotheryx-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.biotheryx.com/
- group: company
  title: ''
  type: About
  url: https://www.biotheryx.com/about-us/
- group: other
  title: ''
  type: Product
  url: https://www.biotheryx.com/pipeline/
- group: other
  title: ''
  type: Research
  url: https://www.biotheryx.com/our-science/
- group: other
  title: ''
  type: Team
  url: https://www.biotheryx.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.biotheryx.com/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.biotheryx.com/feed/
- group: company
  title: ''
  type: Careers
  url: https://www.biotheryx.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/biotheryx-inc./
created: '2026-08-02'
description: 'BioTheryX is a private, clinical-stage biopharmaceutical company headquartered in San Diego, California, discovering and developing first-in-class targeted protein degraders — both bifunctional degraders and molecular glues — for cancer and inflammatory disease. Its proprietary PRODEGY platform is built on Cereblon-binding expertise carried over from founders who worked on FDA-approved Cereblon modulators. The lead program BTX-9341, a dual CDK4/CDK6 degrader, is in Phase 1 for HR+/HER2- breast cancer, alongside BTX-10908 targeting SOS1 for pan-KRAS mutant cancers and PDE4 degraders for inflammatory conditions; the company also partners with Incyte on molecular glue degrader discovery. BioTheryX is a therapeutics developer with no public developer program: probes on 2026-08-02 returned 404 for /openapi.json, /swagger.json, /api-docs, /llms.txt and every /.well-known/ discovery path on biotheryx.com, and there is no api./developer./docs./portal. subdomain, GitHub organization,
  or published SDK.'
image: https://www.biotheryx.com/wp-content/themes/biotheryx/assets/images/logo.svg
layout: provider
modified: '2026-08-02'
name: BioTheryX
nav: Providers
network: true
overview: 'BioTheryX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Drug Discovery.


  BioTheryX''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biotheryx/biotheryx-2026-08-07T162508.png
security:
- kind: domain-security
  name: BioTheryX Domain Security
  slug: biotheryx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: biotheryx
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Drug Discovery
- Oncology
- Protein Degradation
- Clinical Trials
- Health
website: https://www.biotheryx.com/
---
