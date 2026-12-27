---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Developer surface documented at /docs/langchain exposing three identical offline, zero-API-key tools (lint_live2d_manifest, check_symmetry_pairs, score_rig_readiness) for validating Live2D Cubism PSD '
  name: MakeVTuber Live2D PSD Manifest Linting Tools
  slug: makevtuber-live2d-psd-manifest-linting-tools
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/makevtuber-com/plans/makevtuber-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makevtuber-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makevtuber-com/conventions/makevtuber-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makevtuber-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/makevtuber-com/sandbox/makevtuber-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/makevtuber-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/makevtuber-com/authentication/makevtuber-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makevtuber-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/makevtuber-com/lifecycle/makevtuber-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/makevtuber-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/makevtuber-com/conformance/makevtuber-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makevtuber-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/makevtuber-com/llms/makevtuber-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makevtuber-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/makevtuber-com/mcp/makevtuber-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makevtuber-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/makevtuber-com/hosts/makevtuber-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makevtuber-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/makevtuber-com/vendors/makevtuber-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makevtuber-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/makevtuber-com/packages/makevtuber-com-packages.yml
  title: ''
  type: SDKs
  url: packages/makevtuber-com-packages.yml
- group: build
  href: https://artifacts.apis.io/makevtuber-com/packages/makevtuber-com-packages.yml
  title: ''
  type: Packages
  url: packages/makevtuber-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/makevtuber-com/security/makevtuber-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makevtuber-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makevtuber.com/
- group: docs
  title: ''
  type: Documentation
  url: https://makevtuber.com/docs/langchain
- group: commercial
  title: ''
  type: Pricing
  url: https://makevtuber.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makevtuber.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makevtuber.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Peternil91
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://makevtuber.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: MakeVTuber is a browser-based 2D VTuber model studio that turns a single front-facing character illustration into stream-ready assets. It generates reactive PNGTuber state packs (idle, talk, blink, blink-and-talk) sized for OBS and veadotube mini, splits flat PNG or JPEG art into named, inpainted Live2D PSD layers with occlusion painting for Cubism rigging, and includes an AI character generator covering anime, chibi, pixel, Western cartoon, furry anthro and dark fantasy styles across common streaming aspect ratios. A documented LangChain, Dify and MCP integration surface exposes the Live2D PSD manifest linting workflow to external LLM agents.
image: https://makevtuber.com/imgs/samples/og-home.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 3 tools listed.
  name: MakeVTuber MCP Server
  slug: live2d-psd-lint
modified: '2026-12-24'
name: MakeVTuber
nav: Providers
network: true
overview: 'MakeVTuber is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include VTuber, PNGTuber, Live2D, Character Art, and PSD Layer Splitting.


  MakeVTuber''s developer surface includes sandbox, authentication, documentation, pricing, and 15 more developer resources.'
plans:
- name: MakeVTuber Plans Pricing
  plan_count: 4
  slug: makevtuber-com-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 26.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 63.3
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MakeVTuber Authentication
  slug: makevtuber-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MakeVTuber Domain Security
  slug: makevtuber-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: makevtuber-com
tags:
- VTuber
- PNGTuber
- Live2D
- Character Art
- PSD Layer Splitting
- AI Image Generation
- Streaming Avatars
- OBS
- MCP
website: https://makevtuber.com/
---
