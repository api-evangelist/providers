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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/websitestarter-org/llms/websitestarter-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/websitestarter-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/websitestarter-org/well-known/websitestarter-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/websitestarter-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/websitestarter-org/hosts/websitestarter-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/websitestarter-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/websitestarter-org/vendors/websitestarter-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/websitestarter-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://websitestarter.org/en/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://websitestarter.org/en/privacy/
- group: auth
  href: https://artifacts.apis.io/websitestarter-org/security/websitestarter-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/websitestarter-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://websitestarter.org/
coverage:
  checked: '2026-11-28'
  detail: Documentation is available at the website but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://websitestarter.org/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: 'websitestarter-org is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://websitestarter.org/og-card.png
layout: provider
modified: '2026-11-28'
name: websitestarter-org
nav: Providers
network: true
overview: websitestarter-org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Prompt and Site Migration.
random_paper: 21
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: first-party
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
  name: websitestarter-org Domain Security
  slug: websitestarter-org-domain-security
  summary_line: TLSv1.3
slug: websitestarter-org
tags:
- AI Prompt
- Site Migration
website: https://websitestarter.org/
---
