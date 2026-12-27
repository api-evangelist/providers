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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/prefy-com/changelog/prefy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prefy-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/prefy-com/llms/prefy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prefy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/prefy-com/well-known/prefy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prefy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prefy-com/hosts/prefy-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prefy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prefy-com/vendors/prefy-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prefy-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Prefy-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.prefy.com/app
- group: operate
  title: ''
  type: ChangeLog
  url: https://prefy.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://prefy.com/guides/how-to-audit-ai-agent-privacy-and-zero-llm-vault-setup
- group: auth
  href: https://artifacts.apis.io/prefy-com/security/prefy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prefy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prefy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://prefy.com/how-it-works
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prefy.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prefy.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://prefy.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://prefy.com/support
coverage:
  checked: '2026-12-22'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://prefy.com/how-it-works
  - status: 200
    url: https://dev.prefy.com/app
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Prefy is an AI‑agent workspace offering native apps for macOS, Windows, Linux, iOS, Android, as well as a cloud service and Telegram integration. Users can assemble teams of specialized AI agents, connect to 40+ MCP and OAuth 2.1 connectors, and optionally engage human concierges from Perfect.live for real‑world tasks. The platform provides a bridge for safe computer control, a marketplace of bots, and tools for memory, planning, and execution, all under explicit user approval.
image: https://prefy.com/opengraph-image.png
layout: provider
modified: '2026-12-22'
name: Prefy
nav: Providers
network: true
overview: 'Prefy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workspace, Agents, Automation, and Concierge.


  Prefy''s developer surface includes changelog, getting-started guide, documentation, pricing, support, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 19.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prefy Domain Security
  slug: prefy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prefy-com
tags:
- Artificial Intelligence
- Workspace
- Agents
- Automation
- Concierge
website: https://prefy.com/
---
