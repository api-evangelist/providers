---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP API that runs on the Cyclops computer, used to integrate Cyclops with your own ground control station -- read status and health, start and stop Cyclops, install maps, set the home position, manag
  name: Cyclops Edge API
  slug: cyclops-edge-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/theseus/cli/theseus-cli.yml
  title: ''
  type: CLI
  url: cli/theseus-cli.yml
- group: design
  href: https://artifacts.apis.io/theseus/conventions/theseus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/theseus-conventions.yml
- group: design
  href: https://artifacts.apis.io/theseus/lifecycle/theseus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/theseus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/theseus/errors/theseus-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/theseus-error-codes.yml
- group: design
  href: https://artifacts.apis.io/theseus/errors/theseus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theseus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theseus/conformance/theseus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theseus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theseus/llms/theseus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theseus-llms.txt
- group: agent
  href: https://artifacts.apis.io/theseus/mcp/theseus-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theseus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/theseus/well-known/theseus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theseus-well-known.yml
- group: other
  href: https://artifacts.apis.io/theseus/hosts/theseus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theseus-hosts.yml
- group: build
  href: https://artifacts.apis.io/theseus/integrations/theseus-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/theseus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/theseus/vendors/theseus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theseus-vendors.yml
- group: build
  href: https://artifacts.apis.io/theseus/packages/theseus-packages.yml
  title: ''
  type: SDKs
  url: packages/theseus-packages.yml
- group: build
  href: https://artifacts.apis.io/theseus/packages/theseus-packages.yml
  title: ''
  type: Packages
  url: packages/theseus-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.theseus.us\
- group: auth
  href: https://artifacts.apis.io/theseus/security/theseus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theseus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theseus.us/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.theseus.us/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.theseus.us/cyclops/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.theseus.us/cyclops/developers/edge-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.theseus.us/cyclops/faq
- group: company
  title: ''
  type: Blog
  url: https://www.theseus.us/blog/theseus-seed
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Theseus-Dev
- group: start
  title: ''
  type: Login
  url: https://dashboard.theseus.us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theseus.us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theseus.us/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.theseus.us/llms.txt
created: '2026-12-24'
description: Theseus is a Y Combinator-backed US defense technology company building GPS-denied visual autonomy for drones. Its software-only Cyclops visual positioning system compares live EO or LWIR camera imagery against pre-generated reference maps to estimate vehicle position in real time when GPS is jammed, spoofed or unavailable, and outputs positions to the flight controller over standard MAVLink (ArduPilot-native). Cyclops runs on commodity NDAA-compliant compute such as Raspberry Pi 5 and Nvidia Jetson, is configured through the Vozilla ground control software, and exposes a local HTTP Edge API on the Cyclops computer for status, control, maps, recordings, flight logs and licensing.
image: https://cdn.prod.website-files.com/679ce8faa835bf53624cc14d/679ce8faa835bf53624cc169_webclip.png
layout: provider
mcp_servers:
- description: Hosted documentation MCP server for Theseus Docs (GitBook-generated), advertised in the provider's own llms.txt ("Agents can also search and read this documentation through its MCP server"). It search
  name: Theseus Docs MCP Server
  slug: theseus-docs-mcp-server
modified: '2026-12-24'
name: Theseus
nav: Providers
network: true
overview: 'Theseus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Defense, GPS-Denied Navigation, and Visual Positioning.


  Theseus'' developer surface includes CLI, documentation, getting-started guide, API reference, engineering blog, and 22 more developer resources.'
plans:
- name: Theseus Plans Pricing
  plan_count: 0
  slug: theseus-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Theseus Rate Limits
  slug: theseus-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 27.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Theseus Authentication
  slug: theseus-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Theseus Domain Security
  slug: theseus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theseus
tags:
- Company
- Drones
- Defense
- GPS-Denied Navigation
- Visual Positioning
- Autonomy
- MAVLink
- Edge Computing
website: https://www.theseus.us/
---
