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
  href: https://artifacts.apis.io/lettras-org/vendors/lettras-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lettras-org-vendors.yml
- group: other
  href: https://artifacts.apis.io/lettras-org/hosts/lettras-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lettras-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lettras.org/es/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lettras.org/es/privacidad
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lettras.org/en/developers
- group: auth
  href: https://artifacts.apis.io/lettras-org/security/lettras-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lettras-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lettras.org/
coverage:
  checked: '2026-11-15'
  detail: The developer portal provides only HTML documentation with no machine‑readable OpenAPI, GraphQL, or AsyncAPI specifications.
  evidence:
  - status: 200
    url: https://www.lettras.org/en/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Lettras (lettras.org) offers free word search puzzles, Sudoku, and crossword games in multiple languages, providing printable PDFs, solutions, and SDKs. The platform supports accented characters and includes a variety of puzzle generators for social media, educational use, and casual entertainment, catering to a global audience with accessible, ad‑free gameplay.
image: https://www.lettras.org/og/og-image-es.png
layout: provider
modified: '2026-11-15'
name: Lettras
nav: Providers
network: true
overview: Lettras is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Puzzles, Games, Free, and Multilingual.
random_paper: 20
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lettras-org/lettras-org-2026-12-08T224453.png
security:
- kind: domain-security
  name: Lettras Domain Security
  slug: lettras-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: lettras-org
tags:
- Company
- Puzzles
- Games
- Free
- Multilingual
- SDK
website: https://lettras.org/
---
