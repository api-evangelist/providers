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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides alt‑text, captions, detailed descriptions and chart tables via a remote MCP server. Documentation at the Guides page.
  name: Image Describer API
  slug: image-describer-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/imgdescriber-net/plans/imgdescriber-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgdescriber-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/imgdescriber-net/llms/imgdescriber-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgdescriber-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/imgdescriber-net/well-known/imgdescriber-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgdescriber-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/imgdescriber-net/hosts/imgdescriber-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imgdescriber-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/imgdescriber-net/vendors/imgdescriber-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imgdescriber-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgdescriber.net/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://imgdescriber.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgdescriber.net/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://imgdescriber.net/sign-in
- group: company
  title: ''
  type: Blog
  url: https://imgdescriber.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://imgdescriber.net/pricing
- group: auth
  href: https://artifacts.apis.io/imgdescriber-net/security/imgdescriber-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgdescriber-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgdescriber.net
- group: docs
  title: ''
  type: Documentation
  url: https://imgdescriber.net/mcp-server
- group: start
  title: ''
  type: GettingStarted
  url: https://imgdescriber.net/mcp-server
coverage:
  checked: '2026-12-13'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are published.
  evidence:
  - status: 200
    url: https://imgdescriber.net/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Image Describer provides an AI‑powered service that generates alt‑text, captions, detailed descriptions, and chart tables for images, ensuring WCAG‑checked accessibility. Users can connect via a remote MCP server to integrate with Claude, ChatGPT, Cursor, or VS Code, receiving automatically generated, compliance‑ready text for up to 500 images.
image: https://imgdescriber.net/og.jpg
layout: provider
modified: '2026-12-13'
name: imgdescriber.net
nav: Providers
network: true
overview: 'imgdescriber.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image-Accessibility, AI-Generated-Alt-Text, and WCAG.


  imgdescriber.net''s developer surface includes support, engineering blog, pricing, documentation, getting-started guide, and 10 more developer resources.'
plans:
- name: imgdescriber.net Plans Pricing
  plan_count: 13
  slug: imgdescriber-net-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: imgdescriber.net Domain Security
  slug: imgdescriber-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgdescriber-net
tags:
- Company
- Image-Accessibility
- AI-Generated-Alt-Text
- WCAG
website: https://imgdescriber.net
---
