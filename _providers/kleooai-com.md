---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kleo AI provides an MCP server for video and image generation; documentation is at the Guides section.
  name: Kleo AI API
  slug: kleo-ai
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kleooai-com/plans/kleooai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kleooai-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/kleooai-com/authentication/kleooai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kleooai-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kleooai-com/llms/kleooai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kleooai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kleooai-com/hosts/kleooai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kleooai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kleooai-com/vendors/kleooai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kleooai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kleooai.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kleooai.com/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://kleooai.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://kleooai.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://kleooai.com/integrations/claude/
- group: auth
  href: https://artifacts.apis.io/kleooai-com/security/kleooai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kleooai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kleooai.com/
coverage:
  checked: '2026-11-13'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://kleooai.com/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kleo AI is an AI‑powered creative studio that lets users generate videos, images, voice‑overs, music and full narrated films by chatting with the system. It offers a free starter credit, transparent pricing per credit, and integrates with popular assistants like Claude, ChatGPT, Grok, Cursor and Claude Code. The platform runs on its own MCP server (mcp.kleooai.com) and provides tools for creators, including a marketplace for earnings.
image: https://kleooai.com/brand/kleo-social-1200x630-2400.png
layout: provider
modified: '2026-11-13'
name: Kleo AI
nav: Providers
network: true
overview: 'Kleo AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Image, Voice, and Creative.


  Kleo AI''s developer surface includes authentication, pricing, documentation, getting-started guide, and 8 more developer resources.'
plans:
- name: Kleo AI Plans Pricing
  plan_count: 4
  slug: kleooai-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/kleooai-com/kleooai-com-2026-12-08T223010.png
security:
- kind: authentication
  name: Kleo AI Authentication
  slug: kleooai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kleo AI Domain Security
  slug: kleooai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kleooai-com
tags:
- Artificial Intelligence
- Video
- Image
- Voice
- Creative
website: https://kleooai.com/
---
