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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nalegalu-org/llms/nalegalu-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nalegalu-org-llms.txt
- group: other
  href: https://artifacts.apis.io/nalegalu-org/hosts/nalegalu-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nalegalu-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/nalegalu-org/vendors/nalegalu-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nalegalu-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nalegalu-org/security/nalegalu-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nalegalu-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nalegalu.org/
- group: docs
  title: ''
  type: Documentation
  url: https://nalegalu.org/docs.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nalegaluorg/nalegalu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nalegalu.org/polityka-prywatnosci.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nalegalu.org/warunki-korzystania.html
- group: other
  title: ''
  type: CookiePolicy
  url: https://nalegalu.org/polityka-cookies.html
coverage:
  checked: '2026-11-19'
  detail: No machine‑readable API contract was discovered despite probing common spec URLs on the reported API host and the website provided no documentation links.
  evidence:
  - status: 200
    url: https://nalegalu.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nalegalu provides open, structured Polish legal data for humans and AI. It aggregates statutes, regulations, and court decisions, normalizes them, and offers them via various formats (Markdown, CSV, JSON) and a live semantic search API for AI assistants. The service is free, CC0‑licensed, and integrates with Claude, ChatGPT, Gemini, and other models, aiming to make public law accessible and machine‑readable.
image: https://nalegalu.org/uploads/logo.jpeg
layout: provider
modified: '2026-11-19'
name: Nalegalu
nav: Providers
network: true
overview: 'Nalegalu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Open Data, Artificial Intelligence, Poland, and Public Domain.


  Nalegalu''s developer surface includes documentation and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.65
      facet: regulatory
      mean: 13.3
      score: 9.0
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nalegalu Domain Security
  slug: nalegalu-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nalegalu-org
tags:
- Legal Tech
- Open Data
- Artificial Intelligence
- Poland
- Public Domain
website: https://nalegalu.org/
---
