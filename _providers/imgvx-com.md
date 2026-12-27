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
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ImgVX AI provides a free browser‑based image editing toolkit with AI features, documented at the Guides page.
  name: ImgVX AI
  slug: imgvx-ai
- description: 'ImgVX AI API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: ImgVX AI API
  slug: imgvx-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/imgvx-com/plans/imgvx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgvx-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/imgvx-com/rules/imgvx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/imgvx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/imgvx-com/vocabulary/imgvx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imgvx-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/imgvx-com/changelog/imgvx-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/imgvx-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/imgvx-com/conformance/imgvx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imgvx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imgvx-com/llms/imgvx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgvx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/imgvx-com/mcp/imgvx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imgvx-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imgvx-com/well-known/imgvx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgvx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/imgvx-com/hosts/imgvx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgvx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/imgvx-com/vendors/imgvx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imgvx-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://imgvx.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://imgvx.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://imgvx.com/whats-new/
- group: auth
  href: https://artifacts.apis.io/imgvx-com/security/imgvx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgvx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgvx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://imgvx.com/about/
- group: company
  title: ''
  type: Blog
  url: https://imgvx.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgvx.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgvx.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://imgvx.com/contact/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or documentation pages.
  evidence:
  - status: 404
    url: https://api.imgvx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: ImgVX AI is an independent, free image toolkit that runs entirely in the browser, offering AI-powered photo editing, upscaling, background removal, and a suite of 100+ tools without sign‑up, login, or uploading images to a server. Operated by sole proprietor Ismail Farooq in Lahore, Pakistan, the platform monetizes via Google AdSense and Amazon Associates, keeping all tools 100% free while ensuring user privacy by processing images locally on the device.
image: https://imgvx.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at imgvx.com.
  name: ImgVX AI MCP Server
  slug: imgvx-com-mcp-yml
modified: '2026-11-12'
name: ImgVX AI
nav: Providers
network: true
overview: 'ImgVX AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Image Editing, Artificial Intelligence, Browser-Based, and Privacy.


  The ImgVX AI catalog on APIs.io includes 1 Spectral governance ruleset.


  ImgVX AI''s developer surface includes changelog, pricing, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: ImgVX AI Plans Pricing
  plan_count: 1
  slug: imgvx-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: ImgVX AI API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: imgvx-com-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 24.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 8.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 11.6
    discoverability: 60.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imgvx-com/imgvx-com-2026-12-08T220115.png
security:
- kind: domain-security
  name: ImgVX AI Domain Security
  slug: imgvx-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imgvx-com
tags:
- Image Editing
- Artificial Intelligence
- Browser-Based
- Privacy
website: https://imgvx.com/
---
