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
  href: https://artifacts.apis.io/q32-bio/hosts/q32-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/q32-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/q32-bio/vendors/q32-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/q32-bio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/q32-bio/security/q32-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/q32-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.q32bio.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.q32bio.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.q32bio.com/privacy-policy
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.q32bio.com
coverage:
  checked: '2026-12-24'
  detail: OpenAPI spec URL returned 404, and no machine‑readable documentation was found.
  evidence:
  - status: 404
    url: https://www.q32bio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Q32 Bio is a biotechnology company focused on developing targeted immune therapeutics for autoimmune and inflammatory diseases. Their lead program, Bempikibart (ADX-914), is a fully human anti‑interleukin‑7 receptor alpha monoclonal antibody currently in Phase 2 trials for alopecia areata. The company provides detailed information on its science, pipeline, team, and investor resources through its corporate website, which includes sections such as Science, Our Approach, Pipeline, and Investor Relations.
layout: provider
modified: '2026-12-20'
name: Q32 Bio
nav: Providers
network: true
overview: Q32 Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Immunotherapy, Autoimmune Diseases, Clinical Trials, and Investor Relations.
random_paper: 13
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.08
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Q32 Bio Domain Security
  slug: q32-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: q32-bio
tags:
- Biotechnology
- Immunotherapy
- Autoimmune Diseases
- Clinical Trials
- Investor Relations
website: https://www.q32bio.com
---
