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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sirnaomics API (no public contract discovered)
  name: Sirnaomics API
  slug: sirnaomics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sirnaomics/llms/sirnaomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sirnaomics-llms.txt
- group: other
  href: https://artifacts.apis.io/sirnaomics/hosts/sirnaomics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sirnaomics-hosts.yml
- group: other
  href: https://artifacts.apis.io/sirnaomics/vendors/sirnaomics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sirnaomics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sirnaomics.com/media/gphfphhn/terms-of-reference-of-the-audit-committee-under-the-board-of-directors.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://sirnaomics.com/en/news/
- group: auth
  href: https://artifacts.apis.io/sirnaomics/security/sirnaomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirnaomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sirnaomics.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on api.sirnaomics.com despite probing known spec endpoints.
  evidence:
  - status: 0
    url: https://api.sirnaomics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Sirnaomics is the first to achieve positive Phase IIb clinical outcomes in oncology clinical-stage RNA therapeutics biopharmaceutical company with a strong presence in both China and the U.S. that is discovering and developing innovative drugs for indications with significant unmet medical needs and large market opportunities. We have built a professional international team for the discovery and development of RNAi therapeutics and mRNA vaccines and therapeutics, based on our proprietary drug delivery technology platforms.
layout: provider
modified: '2026-12-17'
name: Sirnaomics
nav: Providers
network: true
overview: Sirnaomics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, RNA Therapeutics, Clinical Trials, and Drug Development.
random_paper: 0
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
    artifact_dirs: 8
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
security:
- kind: domain-security
  name: Sirnaomics Domain Security
  slug: sirnaomics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sirnaomics
tags:
- Company
- Biotechnology
- RNA Therapeutics
- Clinical Trials
- Drug Development
website: https://sirnaomics.com
---
