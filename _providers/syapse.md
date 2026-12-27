---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/syapse/security/syapse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syapse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syapse.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/syapse
- group: build
  href: https://artifacts.apis.io/syapse/packages/syapse-packages.yml
  title: ''
  type: Packages
  url: packages/syapse-packages.yml
coverage:
  checked: '2026-08-29'
  detail: 'Syapse was fully absorbed into N-Power Medicine (stock-for-stock, closed 2024-12-30) and its entire web property was retired the same week: syapse.com and www.syapse.com now answer every path — including an invented control path — with the identical 292-byte HTML meta-refresh stub to npowermedicine.com, Last-Modified 2025-01-12, so there is no docs host, no API host and no contract left to read.'
  evidence:
  - status: 200
    url: https://syapse.com/
  - status: 200
    url: https://syapse.com/this-path-does-not-exist-9f3a
  - status: 200
    url: https://syapse.com/openapi.json
  - status: 200
    url: https://www.syapse.com/.well-known/security.txt
  - status: 404
    url: https://www.npowermedicine.com/openapi.json
  reason: defunct
  state: none
created: '2026-08-29'
description: 'Syapse was a San Francisco precision-medicine software company, founded in 2008, that built a real-world evidence platform for community oncology. Its product integrated structured clinical data from health-system EHRs with genomic/NGS results to support molecular tumor boards, care coordination, quality improvement and life-sciences research, and it ran the Syapse Learning Health Network of community health systems alongside collaborations with Roche, Amgen and the US Department of Veterans Affairs. Syapse Holdings was acquired by N-Power Medicine in a stock-for-stock exchange that closed 2024-12-30 and was announced 2025-01-12; its network of 1,000+ community oncologists, its data and technology stack, and its team were folded into N-Power Medicine''s always-on community clinical-research model. The Syapse brand has since been fully retired: syapse.com now serves nothing but a 292-byte meta-refresh stub redirecting to npowermedicine.com, dated 2025-01-12. Syapse never published
  a public developer program, and no public API, OpenAPI/AsyncAPI/GraphQL contract, SDK or developer portal survives.'
image: https://avatars.githubusercontent.com/u/1268822?v=4
layout: provider
modified: '2026-08-29'
name: Syapse
nav: Providers
network: true
overview: Syapse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Precision Medicine, and Real-World Evidence.
random_paper: 21
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.76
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.8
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
screenshot: https://apis.io/screenshots/syapse/syapse-2026-09-02T161430.png
security:
- kind: domain-security
  name: Syapse Domain Security
  slug: syapse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: syapse
tags:
- Company
- Healthcare
- Oncology
- Precision Medicine
- Real-World Evidence
- Clinical Research
- Health Data
- Life Sciences
- Acquired
website: https://syapse.com/
---
