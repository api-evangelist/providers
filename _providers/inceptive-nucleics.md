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
  href: https://artifacts.apis.io/inceptive-nucleics/hosts/inceptive-nucleics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inceptive-nucleics-hosts.yml
- group: other
  href: https://artifacts.apis.io/inceptive-nucleics/vendors/inceptive-nucleics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inceptive-nucleics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inceptive.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://inceptive.com/blog/alnylam-ai-rnai-therapeutics-partnership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/inceptive-nucleics/security/inceptive-nucleics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inceptive-nucleics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inceptive.com/
coverage:
  checked: '2026-12-04'
  detail: Inceptive Nucleics provides biotech services and does not expose a software API.
  evidence:
  - status: 0
    url: https://api.inceptive.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: Inceptive builds end‑to‑end foundation AI models that design sequence‑based medicines such as mRNA, siRNA, ASOs, and peptides. It partners with drugmakers to customize these models, generate experimental data, and validate designs in‑vitro and in‑vivo, aiming to accelerate discovery of novel therapeutics. The company was founded in 2021 and operates from Palo Alto, Berlin, and Zurich.
image: https://cdn.prod.website-files.com/693b0baff459e33af90871b8/6942b6c5dbb9fb820fb77126_OpenGraph.jpg
layout: provider
modified: '2026-12-04'
name: Inceptive Nucleics
nav: Providers
network: true
overview: 'Inceptive Nucleics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Drug Discovery, Foundation Models, and Sequence‑based therapeutics.


  Inceptive Nucleics'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.96
      facet: regulatory
      mean: 17.9
      score: 4.8
      weight: 0.15
    base: 7.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inceptive-nucleics/inceptive-nucleics-2026-12-08T220306.png
security:
- kind: domain-security
  name: Inceptive Nucleics Domain Security
  slug: inceptive-nucleics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: inceptive-nucleics
tags:
- AI Drug Discovery
- Foundation Models
- Sequence‑based therapeutics
website: https://inceptive.com/
---
