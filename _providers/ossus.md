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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ossus.com/blog/feed.xml
- group: auth
  href: https://artifacts.apis.io/ossus/security/ossus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ossus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ossus/security/ossus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ossus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ossus.com
- group: company
  title: ''
  type: Blog
  url: https://www.ossus.com/blog
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ossus.com/
- group: other
  href: https://artifacts.apis.io/ossus/compliance/ossus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ossus-compliance.yml
created: '2026-07-17'
description: 'Ossus builds AI-native intelligence for cultural institutions, starting with libraries. Its flagship product is Ossus ILS, a modern integrated library system that unifies cataloguing, circulation, acquisitions, analytics, and patron discovery in one interface, with an AI copilot that drafts MARC records, subjects, and classifications for librarian approval. A lighter product, Librar, targets school libraries with fast mobile setup. AI add-ons cover camera-based shelf inventory, vendor comparison for purchasing, and grant finding. Ossus emphasizes privacy-first design: it does not train on or sell customer data and works only with catalogue metadata rather than borrower records. Ossus is a Y Combinator (Winter 2026) company based in San Francisco.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ossus.png
layout: provider
modified: '2026-10-06'
name: Ossus
nav: Providers
network: true
overview: 'Ossus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Library, Library Management, Integrated Library System, and Cataloguing.


  Ossus'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.4
      score: 7.4
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ossus/ossus-2026-08-07T191015.png
security:
- kind: domain-security
  name: Ossus Domain Security
  slug: ossus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ossus Trust Center
  slug: ossus-trust-center
  summary_line: SOC 2, ISO 27001
slug: ossus
tags:
- Company
- Library
- Library Management
- Integrated Library System
- Cataloguing
- MARC
- Cultural Institutions
- Artificial Intelligence
- Education
website: https://www.ossus.com
---
