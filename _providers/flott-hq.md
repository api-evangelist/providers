---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Flott's key-authenticated REST API. The public Flott API Portal at api.flotthq.com states "To access the API, please use your API key in the request headers" with base api.flotthq.com/v1/; the referen
  name: Flott API
  slug: flott-api
- description: 'Remote MCP server documented in Flott''s own GitHub repo FlottHQ/agent-plugins (.mcp.json and README) at https://mcp.flotthq.com/mcp; clients sign in to Flott (OAuth) or send a bearer token created at '
  name: Flott MCP Server
  slug: flott-mcp-server
artifact_total: 19
common:
- group: build
  href: https://artifacts.apis.io/flott-hq/integrations/flott-hq-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flott-hq-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/flott-hq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/flott-hq/authentication/flott-hq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flott-hq-authentication.yml
- group: design
  href: https://artifacts.apis.io/flott-hq/lifecycle/flott-hq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flott-hq-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/flott-hq/llms/flott-hq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flott-hq-llms.txt
- group: agent
  href: https://artifacts.apis.io/flott-hq/mcp/flott-hq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flott-hq-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flott-hq/well-known/flott-hq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flott-hq-well-known.yml
- group: other
  href: https://artifacts.apis.io/flott-hq/hosts/flott-hq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flott-hq-hosts.yml
- group: other
  href: https://artifacts.apis.io/flott-hq/vendors/flott-hq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flott-hq-vendors.yml
- group: build
  href: https://artifacts.apis.io/flott-hq/packages/flott-hq-packages.yml
  title: ''
  type: SDKs
  url: packages/flott-hq-packages.yml
- group: build
  href: https://artifacts.apis.io/flott-hq/packages/flott-hq-packages.yml
  title: ''
  type: Packages
  url: packages/flott-hq-packages.yml
- group: auth
  href: https://artifacts.apis.io/flott-hq/security/flott-hq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flott-hq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flotthq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.flotthq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flotthq.com/
- group: start
  title: ''
  type: Login
  url: https://console.flotthq.com/sign-in
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flotthq.com/
- group: operate
  title: ''
  type: Support
  url: https://www.flotthq.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flotthq.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flotthq.com/privacy-policy
created: '2026-12-16'
description: 'Flott (Flott HQ, flotthq.com) is Y Combinator-backed management software plugged into the physical world: it automates the control of operations by continuously reconciling ERP, WMS, sensor, GPS and dock-camera data against what actually happens on the ground, puts invoices on hold when a discrepancy is detected, and uses AI to build tailored business applications for steps that are not yet digital. It runs a key-authenticated API portal at api.flotthq.com, a sign-in-gated documentation site, a console and a public status page.'
image: https://www.flotthq.com/brand/flott-wordmark.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flotthq.com over streamable HTTP requiring OAuth; 14 tools listed.
  name: Flott MCP Server
  slug: flott
modified: '2026-12-16'
name: Flott
nav: Providers
network: true
overview: 'Flott is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Logistics, Operational Control, and Business Applications.


  Flott''s developer surface includes authentication, documentation, support, and 17 more developer resources.'
plans:
- name: Flott Plans Pricing
  plan_count: 0
  slug: flott-hq-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Flott Rate Limits
  slug: flott-hq-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flott Authentication
  slug: flott-hq-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Flott Domain Security
  slug: flott-hq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 12
skills:
- name: flott-asset-models
  slug: flott-hq-asset-models
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-asset-models.md
- name: flott-cameras
  slug: flott-hq-cameras
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-cameras.md
- name: flott-concierge
  slug: flott-hq-concierge
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-concierge.md
- name: flott-controls
  slug: flott-hq-controls
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-controls.md
- name: flott-feeds
  slug: flott-hq-feeds
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-feeds.md
- name: flott-files
  slug: flott-hq-files
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-files.md
- name: flott-looks
  slug: flott-hq-looks
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-looks.md
- name: flott-routines
  slug: flott-hq-routines
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-routines.md
- name: flott-sensor-models
  slug: flott-hq-sensor-models
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-sensor-models.md
- name: flott-services
  slug: flott-hq-services
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-services.md
- name: flott-support
  slug: flott-hq-support
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-support.md
- name: flott-world
  slug: flott-hq-world
  url: https://artifacts.apis.io/flott-hq/skills/flott-hq-world.md
slug: flott-hq
tags:
- Company
- ERP
- Logistics
- Operational Control
- Business Applications
- Artificial Intelligence
- Y Combinator
website: https://www.flotthq.com
---
