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
- group: company
  title: ''
  type: Website
  url: https://www.akstonbio.com/
- group: company
  title: ''
  type: About
  url: https://www.akstonbio.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.akstonbio.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.akstonbio.com/feed/
- group: operate
  title: ''
  type: Contact
  url: https://www.akstonbio.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.akstonbio.com/careers/
- group: other
  title: ''
  type: Team
  url: https://www.akstonbio.com/team/
- group: company
  title: ''
  type: Partners
  url: https://www.akstonbio.com/partners/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akston-biosciences-corporation/
- group: auth
  href: https://artifacts.apis.io/akston-biosciences/security/akston-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akston-biosciences-domain-security.yml
coverage:
  checked: '2026-08-06'
  detail: Akston Biosciences is a veterinary protein-therapeutics developer and manufacturer whose entire web presence is a nine-page WordPress marketing site (about/process/pipeline/news/careers/contact) with no developer section; api., developer., docs. and portal.akstonbio.com are all NXDOMAIN and every spec and .well-known probe returned 404.
  evidence:
  - status: 404
    url: https://www.akstonbio.com/openapi.json
  - status: 404
    url: https://www.akstonbio.com/llms.txt
  - status: 404
    url: https://www.akstonbio.com/.well-known/agent-card.json
  - status: 404
    url: https://www.akstonbio.com/.well-known/security.txt
  - status: 200
    url: https://www.akstonbio.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Akston Biosciences Corporation is a privately held biotechnology company headquartered in Beverly, Massachusetts, founded in 2011 by the team from SmartCells, Inc. and led by CEO Todd Zion, Ph.D. Akston designs, develops and manufactures protein therapeutics built on its proprietary Ambifect Fc-fusion protein platform, with a pipeline focused on companion-animal (veterinary) medicine: PD-L1 monoclonal antibody oncology candidates (AKS-701d, AKS-619d), a long-acting GLP-1 for feline weight management (AKS-562c), an IL-31 targeting therapy for canine pruritus (AKS-699), and NGF-targeting candidates for osteoarthritis pain. Its veterinary insulin program was sold to Dechra in 2024, and human programs continue through the Vakston and Diamune Therapeutics subsidiaries. The company announced a manufacturing expansion in Shreveport, Louisiana. Akston is a therapeutics developer and manufacturer, not a software vendor: it publishes a corporate marketing site and no public API, SDK,
  developer portal or machine-readable specification.'
image: https://www.akstonbio.com/wp-content/themes/ssw-akston/assets/images/header/akston-logo.svg
layout: provider
modified: '2026-08-06'
name: Akston Biosciences
nav: Providers
network: true
overview: 'Akston Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Pharmaceuticals, and Animal Health.


  Akston Biosciences'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/akston-biosciences/akston-biosciences-2026-08-07T161135.png
security:
- kind: domain-security
  name: Akston Biosciences Domain Security
  slug: akston-biosciences-domain-security
  summary_line: TLSv1.3
slug: akston-biosciences
tags:
- Company
- Biotechnology
- Life Sciences
- Pharmaceuticals
- Animal Health
- Veterinary Medicine
- Protein Therapeutics
- Biomanufacturing
website: https://www.akstonbio.com/
---
