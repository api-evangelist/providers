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
  href: https://artifacts.apis.io/qpex-biopharma/hosts/qpex-biopharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qpex-biopharma-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.qpexbio.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.qpexbio.com/company/leadership/
- group: auth
  href: https://artifacts.apis.io/qpex-biopharma/security/qpex-biopharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qpex-biopharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qpexbio.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qpexbio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qpexbio.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/qpex-biopharma/terms/qpex-biopharma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qpex-biopharma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qpex-biopharma/privacy/qpex-biopharma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qpex-biopharma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qpex-biopharma/eligibility/qpex-biopharma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qpex-biopharma-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/qpex-biopharma/data-license/qpex-biopharma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qpex-biopharma-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.qpexbio.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Qpex Biopharma is a biopharmaceutical company focused on developing novel antimicrobial therapies to combat the global threat of antimicrobial resistance (AMR). The company builds a pipeline of innovative antibiotics and anti‑infective agents, aiming to address urgent and serious bacterial and fungal pathogens worldwide. Through advanced research and collaborations, Qpex Biopharma seeks to replenish the dwindling antibiotic pipeline and provide effective treatments for patients in need.
image: https://qpexprod.wpenginepowered.com/wp-content/uploads/gram-negative-bacteria-scaled.webp
layout: provider
modified: '2026-10-22'
name: Qpex Biopharma
nav: Providers
network: true
overview: Qpex Biopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Antimicrobial, Antibiotics, and Healthcare.
random_paper: 38
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.5
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qpex-biopharma/qpex-biopharma-2026-11-03T141800.png
security:
- kind: domain-security
  name: Qpex Biopharma Domain Security
  slug: qpex-biopharma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qpex-biopharma
tags:
- Company
- Biopharma
- Antimicrobial
- Antibiotics
- Healthcare
website: https://www.qpexbio.com
---
