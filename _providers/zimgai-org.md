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
- description: MCP server providing image generation, seed locking, editing, upscaling and credit management via a JSON-RPC style API.
  name: ZimgAI MCP Server
  slug: zimgai-mcp-server
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zimgai-org/plans/zimgai-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zimgai-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zimgai-org/conformance/zimgai-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zimgai-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zimgai-org/llms/zimgai-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zimgai-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/zimgai-org/well-known/zimgai-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zimgai-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/zimgai-org/hosts/zimgai-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zimgai-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/zimgai-org/vendors/zimgai-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zimgai-org-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://zimgai.org/sign-up?callbackUrl=%2F%23editor
- group: auth
  href: https://artifacts.apis.io/zimgai-org/security/zimgai-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zimgai-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zimgai.org
- group: docs
  title: ''
  type: Documentation
  url: https://zimgai.org/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://zimgai.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zimgai.org/pricing
- group: operate
  title: ''
  type: Support
  url: https://zimgai.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zimgai.org/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zimgai.org/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://zimgai.org/mcp
  - status: 200
    url: https://zimgai.org
  reason: partner-login
  state: gated
created: '2026-12-13'
description: ZimgAI provides a text‑to‑image generation service that emphasizes repeatable seeds, allowing users to recreate exact images by preserving the seed value. The platform offers multiple AI models such as Flux, Z‑Image Turbo, and Qwen Image, with pricing plans for individual creators and teams. Users can manage credits, create version trees of prompts, and access tools like prompt‑to‑image, negative‑prompt generation, and seed‑based image variations. The service includes documentation, a pricing page, a blog, and a support portal, and it operates under its own terms of service and privacy policy.
image: https://zimgai.org/og.jpg
layout: provider
modified: '2026-12-13'
name: ZimgAI
nav: Providers
network: true
overview: 'ZimgAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Seeded Images, and Creative Tools.


  ZimgAI''s developer surface includes signup flow, documentation, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: ZimgAI Plans Pricing
  plan_count: 7
  slug: zimgai-org-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.17
      facet: regulatory
      mean: 17.9
      score: 19.0
      weight: 0.15
    base: 24.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZimgAI Domain Security
  slug: zimgai-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zimgai-org
tags:
- Artificial Intelligence
- Image Generation
- Seeded Images
- Creative Tools
website: https://zimgai.org
---
