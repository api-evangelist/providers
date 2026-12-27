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
  href: https://artifacts.apis.io/t-knife/hosts/t-knife-hosts.yml
  title: ''
  type: Hosts
  url: hosts/t-knife-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.t-knife.com/news/
- group: auth
  href: https://artifacts.apis.io/t-knife/security/t-knife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t-knife-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://t-knife.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.t-knife.com/privacy-notice/
- group: other
  title: ''
  type: Imprint
  url: https://www.t-knife.com/imprint/
coverage:
  checked: '2026-12-18'
  detail: The company provides no public API developer program or documentation.
  evidence:
  - status: 200
    url: https://t-knife.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: T Knife Therapeutics develops in vivo cell therapies for solid tumors, delivering engineered T cells directly inside patients via lentiviral vectors. This approach eliminates the need for apheresis, ex vivo manufacturing, and lymphodepletion, aiming to simplify and improve cancer treatment. The company focuses on CAR and TCR platforms targeting solid tumor antigens, with programs such as TK-4204 targeting MUC1. Their pipeline includes multiple candidates addressing blood cancers and autoimmune diseases, emphasizing rapid, patient-friendly therapy delivery.
image: https://www.t-knife.com/themes/default/images/og-image.png
layout: provider
modified: '2026-12-17'
name: T Knife
nav: Providers
network: true
overview: T Knife is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Therapy, Oncology, and In Vivo.
random_paper: 6
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: T Knife Domain Security
  slug: t-knife-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: t-knife
tags:
- Company
- Biotechnology
- Cell Therapy
- Oncology
- In Vivo
website: https://t-knife.com
---
