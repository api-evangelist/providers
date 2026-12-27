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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sumibako-com/plans/sumibako-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sumibako-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sumibako-com/llms/sumibako-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumibako-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sumibako-com/well-known/sumibako-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sumibako-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sumibako-com/hosts/sumibako-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sumibako-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sumibako-com/vendors/sumibako-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sumibako-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sumibako-com/security/sumibako-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumibako-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sumibako.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://sumibako.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://sumibako.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://sumibako.com/sign-up
- group: other
  title: ''
  type: SignIn
  url: https://sumibako.com/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sumibako.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sumibako.com/terms
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or docs host.
  evidence:
  - status: 0
    url: https://api.sumibako.com/openapi.json
  - status: 404
    url: https://sumibako.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sumibako provides a fast, AI‑enhanced note‑taking platform where coding agents can write, store, and retrieve snippets, plans, and other content directly in the browser. Users can create pages, share links, and protect notes with passcodes, while the service integrates with Claude, ChatGPT, Codex, and Cursor. The platform offers a free tier with 1,000 pages, no credit‑card required, and paid plans for larger teams. It emphasizes privacy, offline access, and seamless AI collaboration.
image: https://sumibako.com/opengraph-image?6e00bec4a87818fe
layout: provider
modified: '2026-11-25'
name: Sumibako
nav: Providers
network: true
overview: 'Sumibako is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Note Taking, Collaboration, Privacy, and Free Tier.


  Sumibako''s developer surface includes pricing, engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: Sumibako Plans Pricing
  plan_count: 2
  slug: sumibako-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sumibako Domain Security
  slug: sumibako-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sumibako-com
tags:
- Artificial Intelligence
- Note Taking
- Collaboration
- Privacy
- Free Tier
website: https://sumibako.com/
---
