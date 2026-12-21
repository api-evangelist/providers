---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/imagelayered-io/plans/imagelayered-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagelayered-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/imagelayered-io/llms/imagelayered-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagelayered-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/imagelayered-io/mcp/imagelayered-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imagelayered-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imagelayered-io/well-known/imagelayered-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imagelayered-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/imagelayered-io/hosts/imagelayered-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imagelayered-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/imagelayered-io/vendors/imagelayered-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imagelayered-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagelayered.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://imagelayered.io/support
- group: start
  title: ''
  type: SignUp
  url: https://imagelayered.io/sign-up?callbackUrl=%2F%23studio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagelayered.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://imagelayered.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://imagelayered.io/blog
- group: auth
  href: https://artifacts.apis.io/imagelayered-io/security/imagelayered-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagelayered-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagelayered.io
- group: docs
  title: ''
  type: Documentation
  url: https://imagelayered.io/mcp-server
coverage:
  checked: '2026-12-13'
  detail: The provider's documentation page https://imagelayered.io/mcp-server returns HTML but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://imagelayered.io/mcp-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: ImageLayered.io provides a web‑based tool that converts photos or text prompts into multi‑layered paper‑cut designs. Users can generate 2–8 tonal layers with automatic island checks and bridges, then download SVG, DXF, high‑resolution PNG or screen‑print separations. The service offers a free quick‑layer mode in the browser and an MCP JSON‑RPC endpoint for programmatic access.
image: https://imagelayered.io/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at imagelayered.io requiring an API key.
  name: ImageLayered.io MCP Server
  slug: imagelayered-io-mcp-yml
modified: '2026-12-13'
name: ImageLayered.io
nav: Providers
network: true
overview: 'ImageLayered.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Image Generation, Paper Cut, SVG, and DXF.


  ImageLayered.io''s developer surface includes support, signup flow, pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: ImageLayered.io Plans Pricing
  plan_count: 4
  slug: imagelayered-io-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 17.9
      score: 15.7
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ImageLayered.io Domain Security
  slug: imagelayered-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imagelayered-io
tags:
- Image Generation
- Paper Cut
- SVG
- DXF
website: https://imagelayered.io
---
