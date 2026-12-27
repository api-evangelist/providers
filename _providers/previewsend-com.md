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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP API provides deployment of static sites via JSON-RPC over HTTP. Documentation at https://previewsend.com/docs/mcp
  name: PreviewSend MCP API
  slug: previewsend-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/previewsend-com/plans/previewsend-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/previewsend-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/previewsend-com/llms/previewsend-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/previewsend-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/previewsend-com/well-known/previewsend-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/previewsend-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/previewsend-com/hosts/previewsend-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/previewsend-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/previewsend-com/vendors/previewsend-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/previewsend-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/previewsend-com/security/previewsend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/previewsend-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://previewsend.com/
- group: docs
  title: ''
  type: Documentation
  url: https://previewsend.com/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://previewsend.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://previewsend.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://previewsend.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://previewsend.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://previewsend.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://previewsend.com/contact
coverage:
  checked: '2026-11-21'
  detail: MCP docs provide JSON-RPC but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://previewsend.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PreviewSend provides a platform for client review of static and AI‑built websites. Users can upload a site ZIP or deploy from a coding agent, then share a single link with clients who can comment directly on the page without needing an account. All feedback, approvals, and version history are recorded, with options for password protection, custom domains, and AI‑generated revision prompts. The service offers a free tier and paid plans starting at $7 per month, targeting freelancers and agencies needing fast, secure website preview workflows.
image: https://previewsend.com/opengraph-image.jpg?c4b1e7edb8ef65aa
layout: provider
modified: '2026-11-21'
name: PreviewSend
nav: Providers
network: true
overview: 'PreviewSend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Web Development, Artificial Intelligence, Site Preview, and Collaboration.


  PreviewSend''s developer surface includes documentation, pricing, engineering blog, signup flow, support, and 9 more developer resources.'
plans:
- name: PreviewSend Plans Pricing
  plan_count: 4
  slug: previewsend-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PreviewSend Domain Security
  slug: previewsend-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: previewsend-com
tags:
- Software-as-a-Service
- Web Development
- Artificial Intelligence
- Site Preview
- Collaboration
website: https://previewsend.com/
---
