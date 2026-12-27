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
  href: https://artifacts.apis.io/survbiopharma/hosts/survbiopharma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/survbiopharma-hosts.yml
- group: auth
  href: https://artifacts.apis.io/survbiopharma/security/survbiopharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/survbiopharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.survbiopharma.co.jp/
- group: company
  title: ''
  type: Blog
  url: https://www.survbiopharma.co.jp/en/category/news/
- group: operate
  title: ''
  type: Support
  url: https://www.survbiopharma.co.jp/en/contact-2/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.survbiopharma.co.jp/en/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.survbiopharma.co.jp/en/recruitment/
coverage:
  checked: '2026-12-24'
  detail: Surv BioPharma is a clinical-stage oncolytic-virus drug developer whose WordPress corporate site at www.survbiopharma.co.jp links no developer docs, API or GitHub, and standard contract paths (/openapi.json, /swagger.json, /api-docs, /asyncapi.yaml, agent cards) all return 404.
  evidence:
  - status: 200
    url: https://www.survbiopharma.co.jp/
  - status: 200
    url: https://www.survbiopharma.co.jp/en/
  - status: 404
    url: https://www.survbiopharma.co.jp/openapi.json
  - status: 404
    url: https://www.survbiopharma.co.jp/swagger.json
  - status: 404
    url: https://www.survbiopharma.co.jp/api-docs
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: Surv BioPharma Inc. (サーブ・バイオファーマ株式会社) is a Japanese clinical-stage biopharmaceutical company developing oncolytic virus therapies built on its Surv.m-CRA (survivin-responsive conditionally replicating adenovirus) technology platform, including Surv.m-CRA-1 for primary malignant bone tumors and Surv.m-CRA-2-IC, with the stated mission of creating innovative pharmaceuticals that fulfill unmet medical needs. The company publishes a corporate website only; no public developer API, documentation or developer portal was found.
image: https://www.survbiopharma.co.jp/wp-content/uploads/2023/12/logo.png
layout: provider
modified: '2026-12-24'
name: Surv BioPharma
nav: Providers
network: true
overview: 'Surv BioPharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Oncology, Oncolytic Virus, and Drug Development.


  Surv BioPharma''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.42
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Surv BioPharma Domain Security
  slug: survbiopharma-domain-security
  summary_line: no transport/DNS hardening detected
slug: survbiopharma
tags:
- Company
- Biopharmaceutical
- Oncology
- Oncolytic Virus
- Drug Development
- Japan
website: https://www.survbiopharma.co.jp/
---
