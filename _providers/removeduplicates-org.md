---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/removeduplicates-org/llms/removeduplicates-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/removeduplicates-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/removeduplicates-org/well-known/removeduplicates-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/removeduplicates-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/removeduplicates-org/hosts/removeduplicates-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/removeduplicates-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/removeduplicates-org/vendors/removeduplicates-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/removeduplicates-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://removeduplicates.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://removeduplicates.org/privacy
- group: auth
  href: https://artifacts.apis.io/removeduplicates-org/security/removeduplicates-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/removeduplicates-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://removeduplicates.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://removeduplicates.org/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: Remove Duplicates provides a free online tool that eliminates duplicate lines and entries from text lists, CSV files, and spreadsheets. Users can paste text, upload files up to 5 MB, and apply options such as case‑insensitivity, trimming spaces, and preserving order. The service runs entirely in the browser, ensuring that data never leaves the user’s device, and it is offered without registration or cost.
image: https://removeduplicates.org/og-image.png
layout: provider
modified: '2026-11-23'
name: removeduplicates-org
nav: Providers
network: true
overview: removeduplicates-org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Cleaning, Text Processing, Browser Tool, Excel tool, and CSV processing.
random_paper: 17
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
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
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: removeduplicates-org Domain Security
  slug: removeduplicates-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: removeduplicates-org
tags:
- Data Cleaning
- Text Processing
- Browser Tool
- Excel tool
- CSV processing
- Privacy
website: https://removeduplicates.org/
---
