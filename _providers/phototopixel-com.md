---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/phototopixel-com/plans/phototopixel-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phototopixel-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/phototopixel-com/llms/phototopixel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phototopixel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/phototopixel-com/mcp/phototopixel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phototopixel-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/phototopixel-com/well-known/phototopixel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phototopixel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/phototopixel-com/hosts/phototopixel-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phototopixel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/phototopixel-com/vendors/phototopixel-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phototopixel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phototopixel.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://phototopixel.com/support
- group: start
  title: ''
  type: SignUp
  url: https://phototopixel.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phototopixel.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://phototopixel.com/blog
- group: auth
  href: https://artifacts.apis.io/phototopixel-com/security/phototopixel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phototopixel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phototopixel.com
- group: docs
  title: ''
  type: Documentation
  url: https://phototopixel.com/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://phototopixel.com/pricing.md
- group: agent
  title: ''
  type: LLMs
  url: https://phototopixel.com/llms.txt
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://phototopixel.com/mcp
  - status: 200
    url: https://phototopixel.com
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Photo to Pixel provides a free online tool that converts user‑uploaded photos into cross‑stitch patterns, generating printable PDFs with DMC or Anchor chart symbols, bead layouts for Perler or Hama, and detailed skein counts. The service runs entirely in the browser, offering instant results without requiring registration, and includes options for customizing pattern size, color palettes, and export formats.
image: https://phototopixel.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at phototopixel.com requiring OAuth.
  name: Photo to Pixel MCP Server
  slug: phototopixel-com-mcp-yml
modified: '2026-12-25'
name: Photo to Pixel
nav: Providers
network: true
overview: 'Photo to Pixel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cross-Stitch, Photo Conversion, and Browser-Based.


  Photo to Pixel''s developer surface includes support, signup flow, engineering blog, documentation, pricing, and 11 more developer resources.'
plans:
- name: Photo to Pixel Plans Pricing
  plan_count: 1
  slug: phototopixel-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Photo to Pixel Domain Security
  slug: phototopixel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phototopixel-com
tags:
- Company
- Cross-Stitch
- Photo Conversion
- Browser-Based
website: https://phototopixel.com
---
