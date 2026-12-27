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
- description: Official documentation for HyperCodeMotion API providing AI motion graphics generation.
  name: HyperCodeMotion API
  slug: hypercodemotion-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hypercodemotion-com/llms/hypercodemotion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypercodemotion-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hypercodemotion-com/hosts/hypercodemotion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypercodemotion-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypercodemotion-com/vendors/hypercodemotion-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypercodemotion-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hypercodemotion.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypercodemotion.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jasp402
- group: docs
  title: ''
  type: Documentation
  url: https://www.hypercodemotion.com/docs
- group: auth
  href: https://artifacts.apis.io/hypercodemotion-com/security/hypercodemotion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypercodemotion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hypercodemotion.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation is HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.hypercodemotion.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HyperCodeMotion provides a free AI motion graphics generator and JSON video editor. Users can turn Claude, MCP, or ChatGPT prompts into editable UI and SaaS animations at zero token cost, exporting MP4 files. The platform offers AI-driven motion graphics creation, editing tools, and integration capabilities for developers and creators.
image: https://www.hypercodemotion.com/og-image.png
layout: provider
modified: '2026-11-11'
name: HyperCodeMotion
nav: Providers
network: true
overview: 'HyperCodeMotion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Motion Graphics, Video Editing, and Generator.


  HyperCodeMotion''s developer surface includes documentation and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.34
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HyperCodeMotion Domain Security
  slug: hypercodemotion-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hypercodemotion-com
tags:
- Artificial Intelligence
- Motion Graphics
- Video Editing
- Generator
website: https://www.hypercodemotion.com/
---
