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
- group: agent
  href: https://artifacts.apis.io/vector-biomed/llms/vector-biomed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vector-biomed-llms.txt
- group: other
  href: https://artifacts.apis.io/vector-biomed/hosts/vector-biomed-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vector-biomed-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vectorbiomed.com/category/news/
- group: auth
  href: https://artifacts.apis.io/vector-biomed/security/vector-biomed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vector-biomed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vectorbiomed.com/
- group: company
  title: ''
  type: Blog
  url: https://vectorbiomed.com/about/news-and-press/
- group: operate
  title: ''
  type: Support
  url: https://vectorbiomed.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vectorbiomed.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vectorbiomed
- group: other
  title: ''
  type: NasdaqPrivateMarket
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-24'
  detail: Vector BioMed is a lentiviral vector design and manufacturing CDMO whose WordPress site, sitemap and Yoast llms.txt link no developer docs or API, api.vectorbiomed.com does not resolve, and preflight spec probes on vectorbiomed.com found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://vectorbiomed.com/
  - status: 200
    url: https://vectorbiomed.com/llms.txt
  - status: 200
    url: https://vectorbiomed.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Vector BioMed is a public benefit corporation that provides lentiviral vector design and manufacturing to empower research and advance gene therapies, including CAR-T cell therapies. Its LENTIVERSE platform offers modular, pre-validated lentiviral vector solutions intended to reduce costs, accelerate timelines and avoid royalty-based constraints, with a focus on making advanced therapies more accessible and affordable in lower-resource settings and underserved regions. The company's site does not publish a public developer API.
image: https://vectorbiomed.com/wp-content/uploads/2025/09/home-hero.jpg
layout: provider
modified: '2026-12-24'
name: Vector BioMed
nav: Providers
network: true
overview: 'Vector BioMed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Therapy, Lentiviral Vectors, and CAR-T.


  Vector BioMed''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vector BioMed Domain Security
  slug: vector-biomed-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vector-biomed
tags:
- Company
- Biotechnology
- Gene Therapy
- Lentiviral Vectors
- CAR-T
- Cell and Gene Therapy
- Manufacturing
- Life Sciences
website: https://vectorbiomed.com/
---
