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
- description: Remote MCP server for integration with AI tools, requires OAuth 2.1 and API keys.
  name: FaceJoy AI MCP
  slug: facejoy-ai-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/facejoy-ai/plans/facejoy-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facejoy-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/facejoy-ai/llms/facejoy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facejoy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/facejoy-ai/well-known/facejoy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facejoy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/facejoy-ai/hosts/facejoy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facejoy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/facejoy-ai/vendors/facejoy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facejoy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facejoy.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://facejoy.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facejoy.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://facejoy.ai/pricing
- group: auth
  href: https://artifacts.apis.io/facejoy-ai/security/facejoy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facejoy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facejoy.ai
- group: docs
  title: ''
  type: Documentation
  url: https://facejoy.ai/mcp-server
coverage:
  checked: '2026-12-13'
  detail: MCP endpoint requires OAuth 2.1 and API keys, returning 401 without credentials.
  evidence:
  - status: 401
    url: https://facejoy.ai/mcp
  reason: auth-required
  state: gated
created: '2026-12-13'
description: FaceJoy.ai offers an AI-powered photo and video template service that lets users upload a single selfie and automatically place their face into a variety of trending templates. The platform provides free starter credits, a credit‑based pricing model, and ensures all generated media is private, deleted after a short period, and never used for training. It includes a remote MCP server for integration with AI tools like Claude, ChatGPT, and Cursor.
image: https://facejoy.ai/og.jpg
layout: provider
modified: '2026-12-13'
name: FaceJoy.ai
nav: Providers
network: true
overview: 'FaceJoy.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Photos, Templates, Face Swap, and Credit-based.


  FaceJoy.ai''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: FaceJoy.ai Plans Pricing
  plan_count: 9
  slug: facejoy-ai-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 17.9
      score: 14.2
      weight: 0.15
    base: 20.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FaceJoy.ai Domain Security
  slug: facejoy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: facejoy-ai
tags:
- Artificial Intelligence
- Photos
- Templates
- Face Swap
- Credit-based
website: https://facejoy.ai
---
