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
  href: https://artifacts.apis.io/1stbiotherapeutics/security/1stbiotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1stbiotherapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/1stbiotherapeutics/llms/1stbiotherapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1stbiotherapeutics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.1stbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.1stbio.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.1stbio.com/contact-us/
coverage:
  checked: '2026-09-05'
  detail: 1ST Biotherapeutics is a clinical-stage drug-discovery company whose entire public web presence is an eight-page WordPress marketing and investor site; no api./developer./docs./ dev./portal. subdomain of 1stbio.com resolves in DNS, every /.well-known/ discovery path 404s, and the only machine-readable endpoint on the domain is the stock WordPress REST API discovery document at /wp-json (namespaces wp/v2, oembed/1.0, yoast/v1, gravityforms/v2) — default CMS infrastructure, not a product API the company designed or supports.
  evidence:
  - status: 200
    url: https://www.1stbio.com/
  - status: 404
    url: https://www.1stbio.com/openapi.json
  - status: 404
    url: https://www.1stbio.com/.well-known/agent-card.json
  - status: 404
    url: https://www.1stbio.com/llms.txt
  - status: 200
    url: https://www.1stbio.com/wp-json
  reason: not-a-software-company
  state: none
created: '2026-09-05'
description: '1ST Biotherapeutics (1STBIO) is a clinical-stage biopharmaceutical company founded in 2016 and headquartered in Gyeonggi-do, South Korea. It discovers and develops novel small-molecule therapeutics for areas of significant unmet medical need, with programs spanning neurodegenerative disease, immuno-oncology, metabolic disease and rare/orphan disease, supported by a genomics-based target discovery capability and an R&D network of academic, hospital, CRO and investor partners. The company sells no software product and operates no developer program: its public web presence is an eight-page corporate and investor site with no API, SDK, developer portal or machine-readable contract of any kind.'
image: https://www.1stbio.com/android-chrome-192x192.png
layout: provider
modified: '2026-09-05'
name: 1ST Biotherapeutics
nav: Providers
network: true
overview: '1ST Biotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Life Sciences.


  1ST Biotherapeutics'' developer surface includes support and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.95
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/1stbiotherapeutics/1stbiotherapeutics-2026-10-11T092014.png
security:
- kind: domain-security
  name: 1ST Biotherapeutics Domain Security
  slug: 1stbiotherapeutics-domain-security
  summary_line: TLSv1.3
slug: 1stbiotherapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Life Sciences
- Healthcare
- Oncology
- Neurodegenerative Disease
- Rare Disease
- South Korea
website: https://www.1stbio.com/
---
