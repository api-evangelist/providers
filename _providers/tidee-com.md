---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for tidee platform offering capture, items, boxes endpoints.
  name: tidee API
  slug: tidee-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tidee-com/plans/tidee-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tidee-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tidee-com/conformance/tidee-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tidee-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tidee-com/llms/tidee-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tidee-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tidee-com/mcp/tidee-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tidee-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tidee-com/well-known/tidee-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tidee-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tidee-com/hosts/tidee-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tidee-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tidee-com/vendors/tidee-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tidee-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tidee-com/packages/tidee-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tidee-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tidee-com/packages/tidee-com-packages.yml
  title: ''
  type: Packages
  url: packages/tidee-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tidee.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tidee.com/en/help/capture-from-slack/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tidee.com/en/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://tidee.com/en/help/getting-started/
- group: auth
  href: https://artifacts.apis.io/tidee-com/security/tidee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tidee.com/
coverage:
  checked: '2026-11-26'
  detail: API reference page is rendered with JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://www.tidee.com/en/help/api-reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: tidee is a productivity platform that consolidates tasks, lists, and ideas into a single workspace. Users can capture thoughts by voice or text, organize items, set priorities, and track progress across devices. The service offers features like voice‑enabled entry, collaborative backlogs, prioritization tools, and integrations with mobile apps, aiming to help individuals and teams stay organized and focused.
image: https://www.tidee.com/img/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.tidee.com requiring OAuth.
  name: tidee MCP Server
  slug: tidee-com-mcp-yml
modified: '2026-11-26'
name: tidee
nav: Providers
network: true
overview: 'tidee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Task Management, Collaboration, Voice Input, and Mobile App.


  tidee''s developer surface includes support, getting-started guide, and 13 more developer resources.'
plans:
- name: tidee Plans Pricing
  plan_count: 3
  slug: tidee-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: tidee Domain Security
  slug: tidee-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tidee-com
tags:
- Productivity
- Task Management
- Collaboration
- Voice Input
- Mobile App
website: https://tidee.com/
---
