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
  href: https://artifacts.apis.io/recludix-pharma/hosts/recludix-pharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recludix-pharma-hosts.yml
- group: other
  href: https://artifacts.apis.io/recludix-pharma/vendors/recludix-pharma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recludix-pharma-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recludixpharma.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recludixpharma.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://recludixpharma.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/recludix-pharma/security/recludix-pharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recludix-pharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recludixpharma.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://recludixpharma.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Recludi​x Pharma is a clinical‑stage biotechnology company that discovers and develops novel oral inhibitors targeting SH2 domains, a protein region previously considered undruggable. It focuses on creating precision medicines for inflammatory diseases such as atopic dermatitis, asthma, and chronic obstructive pulmonary disease. The company conducts a Phase 1 study of its STAT6 inhibitor REX‑8756 in partnership with Sanofi and is advancing a BTK SH2‑domain inhibitor for B‑cell or mast‑cell driven conditions.
image: https://recludixpharma.com/wp-content/uploads/2026/04/home-cols03@2x.webp
layout: provider
modified: '2026-12-17'
name: Recludix Pharma
nav: Providers
network: true
overview: Recludix Pharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Drug Discovery, Inflammatory Diseases, SH2 Domain, and Oral Therapeutics.
random_paper: 22
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recludix Pharma Domain Security
  slug: recludix-pharma-domain-security
  summary_line: TLSv1.3 · HSTS
slug: recludix-pharma
tags:
- Biotechnology
- Drug Discovery
- Inflammatory Diseases
- SH2 Domain
- Oral Therapeutics
- Clinical Stage
- Precision Medicine
website: https://recludixpharma.com
---
