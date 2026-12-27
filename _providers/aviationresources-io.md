---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A free, unauthenticated, stateless Streamable HTTP MCP server for FAA reference material. Tools search the full text of FAA handbooks and advisory circulars, return a page as text plus an image with a
  name: Aviation Resources MCP Server
  slug: aviation-resources-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/aviationresources-io/plans/aviationresources-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aviationresources-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aviationresources-io/conventions/aviationresources-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aviationresources-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aviationresources-io/authentication/aviationresources-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aviationresources-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/aviationresources-io/conformance/aviationresources-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aviationresources-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aviationresources-io/llms/aviationresources-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aviationresources-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aviationresources-io/mcp/aviationresources-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aviationresources-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aviationresources-io/well-known/aviationresources-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aviationresources-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aviationresources-io/hosts/aviationresources-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aviationresources-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aviationresources-io/vendors/aviationresources-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aviationresources-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aviationresources-io/security/aviationresources-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviationresources-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aviationresources.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aviationresources.io/mcp/
- group: company
  title: ''
  type: Blog
  url: https://aviationresources.io/blog/
- group: start
  title: ''
  type: Login
  url: https://app.aviationresources.io/
- group: docs
  title: ''
  type: Reference
  url: https://aviationresources.io/acs/
created: '2026-12-24'
description: 'Aviation Resources builds flight-training software for student pilots and flight departments: an iOS app and web app for studying the FAA Airman Certification Standards (ACS) and the FAA handbooks and advisory circulars they cite, plus a free, public, read-only Model Context Protocol (MCP) server that lets AI assistants search FAA reference material, read and see handbook pages, and return ACS areas of operation, tasks and element codes with citable links.'
image: https://aviationresources.io/static/assets/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.aviationresources.io over streamable HTTP; 4 tools listed.
  name: Aviation Resources MCP Server
  slug: aviation-resources
modified: '2026-12-24'
name: Aviation Resources
nav: Providers
network: true
overview: 'Aviation Resources is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, Flight Training, Education, FAA, and MCP.


  Aviation Resources'' developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Aviation Resources Plans Pricing
  plan_count: 1
  slug: aviationresources-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Aviation Resources Rate Limits
  slug: aviationresources-io-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    base: 21.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.03
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aviation Resources Authentication
  slug: aviationresources-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aviation Resources Domain Security
  slug: aviationresources-io-domain-security
  summary_line: TLSv1.3
slug: aviationresources-io
tags:
- Aviation
- Flight Training
- Education
- FAA
- MCP
- AI Assistant
- Public Domain Content
- Company
website: https://aviationresources.io/
---
