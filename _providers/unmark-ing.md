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
- description: Provides an API for removing content credentials from AI‑generated media. Documentation is at the developer portal.
  name: unmark.ing API
  slug: unmarking-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/unmark-ing/llms/unmark-ing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unmark-ing-llms.txt
- group: other
  href: https://artifacts.apis.io/unmark-ing/hosts/unmark-ing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unmark-ing-hosts.yml
- group: other
  href: https://artifacts.apis.io/unmark-ing/vendors/unmark-ing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unmark-ing-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unmark.ing/developers/
- group: auth
  href: https://artifacts.apis.io/unmark-ing/security/unmark-ing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unmark-ing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unmark.ing/
coverage:
  checked: '2026-11-27'
  detail: Developer portal provides only HTML docs with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 404
    url: https://api.unmark.ing/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: unmarking provides a free HTTP API and hosted MCP server that removes C2PA content credentials from AI‑generated images, video, and audio. The service runs entirely in the browser, ensuring no files are uploaded, and offers developers a simple way to integrate credential removal into their workflows.
image: https://unmark.ing/og.png
layout: provider
modified: '2026-11-27'
name: unmarking
nav: Providers
network: true
overview: unmarking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Content Credentials, and Artificial Intelligence.
random_paper: 17
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: unmarking Domain Security
  slug: unmark-ing-domain-security
  summary_line: TLSv1.3
slug: unmark-ing
tags:
- Company
- Content Credentials
- Artificial Intelligence
website: https://unmark.ing/
---
