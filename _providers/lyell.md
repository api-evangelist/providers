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
api_count: 1
apis:
- description: API endpoints for Lyell Immunopharma services. No public documentation or OpenAPI spec was found.
  name: Lyell API
  slug: lyell-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lyell/llms/lyell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyell-llms.txt
- group: other
  href: https://artifacts.apis.io/lyell/hosts/lyell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lyell-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyell/vendors/lyell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lyell-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://lyell.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/lyell/security/lyell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lyell.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyell.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://lyell.com/cookie-policy/
- group: operate
  title: ''
  type: Contact
  url: https://lyell.com/contact/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.lyell.com/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract could be retrieved from the provider's hosts.
  evidence:
  - status: 0
    url: https://api.lyell.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lyell Immunopharma, Inc. develops next‑generation CAR‑T cell therapies for cancer, aiming to deliver one‑time treatments that provide lasting remissions. The company operates a manufacturing facility and advances a clinical‑stage pipeline targeting hematologic malignancies and solid tumors, with a focus on innovative CAR constructs and manufacturing processes. Lyell is publicly listed and provides extensive information on its pipeline, science, and investor relations on its website.
layout: provider
modified: '2026-12-06'
name: Lyell Immunopharma, Inc.
nav: Providers
network: true
overview: Lyell Immunopharma, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cell Therapy, CAR T‑Cell, Oncology, Clinical Trials, and Manufacturing.
random_paper: 26
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lyell/lyell-2026-12-08T225615.png
security:
- kind: domain-security
  name: Lyell Immunopharma, Inc. Domain Security
  slug: lyell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lyell
tags:
- Cell Therapy
- CAR T‑Cell
- Oncology
- Clinical Trials
- Manufacturing
website: https://lyell.com/
---
