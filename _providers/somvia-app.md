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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/somvia-app/changelog/somvia-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/somvia-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/somvia-app/llms/somvia-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/somvia-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/somvia-app/well-known/somvia-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/somvia-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/somvia-app/hosts/somvia-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/somvia-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/somvia-app/vendors/somvia-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/somvia-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/somvia-app/security/somvia-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somvia-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://somvia.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://somvia.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://somvia.app/terms
- group: operate
  title: ''
  type: Support
  url: https://somvia.app/support
- group: docs
  title: ''
  type: Documentation
  url: https://somvia.app/changelog
coverage:
  checked: '2026-11-25'
  detail: The provider’s website offers HTML documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://somvia.app
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Somvia provides a mobile app that transforms Apple Health data into actionable insights on sleep, recovery, and training. Users can view daily scores, workout analysis, and long‑term trends, and interact with an AI Agent to ask personalized questions about their health metrics. The service offers a private MCP endpoint for agents, integrates with Apple Watch, and supports connections to Claude, ChatGPT, and other AI models.
image: https://somvia.app/assets/og.png
layout: provider
modified: '2026-11-25'
name: Somvia
nav: Providers
network: true
overview: 'Somvia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Fitness, Apple Health, and Artificial Intelligence.


  Somvia''s developer surface includes changelog, support, documentation, and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.51
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Somvia Domain Security
  slug: somvia-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: somvia-app
tags:
- Company
- Health
- Fitness
- Apple Health
- Artificial Intelligence
website: https://somvia.app/
---
