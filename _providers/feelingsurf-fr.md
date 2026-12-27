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
- description: API reference for Feelingsurf, discovered from the provider's site but no machine-readable contract was found.
  name: Feelingsurf API
  slug: feelingsurf-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/feelingsurf-fr/llms/feelingsurf-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feelingsurf-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/feelingsurf-fr/hosts/feelingsurf-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feelingsurf-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/feelingsurf-fr/vendors/feelingsurf-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feelingsurf-fr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feelingsurf.fr/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feelingsurf.fr/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.feelingsurf.fr/pricing
- group: start
  title: ''
  type: Login
  url: https://www.feelingsurf.fr/login
- group: company
  title: ''
  type: Blog
  url: https://blog.feelingsurf.fr
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/feelingsurf
- group: auth
  href: https://artifacts.apis.io/feelingsurf-fr/security/feelingsurf-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feelingsurf-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feelingsurf.fr/
coverage:
  checked: '2026-11-07'
  detail: Provider's documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be retrieved.
  evidence:
  - status: 403
    url: https://api.feelingsurf.fr/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: 'feelingsurf-fr is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.feelingsurf.fr/logo-1024.png
layout: provider
modified: '2026-11-07'
name: feelingsurf-fr
nav: Providers
network: true
overview: 'feelingsurf-fr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  feelingsurf-fr''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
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
  previous_composite: 12.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: feelingsurf-fr Domain Security
  slug: feelingsurf-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feelingsurf-fr
tags:
- Company
website: https://feelingsurf.fr/
---
