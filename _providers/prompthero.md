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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PromptHero provides an API for generating images and videos via AI models, managing prompts, and accessing user galleries.
  name: PromptHero API
  slug: prompthero-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/prompthero/plans/prompthero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prompthero-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/prompthero/llms/prompthero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prompthero-llms.txt
- group: agent
  href: https://artifacts.apis.io/prompthero/well-known/prompthero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prompthero-well-known.yml
- group: other
  href: https://artifacts.apis.io/prompthero/hosts/prompthero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prompthero-hosts.yml
- group: other
  href: https://artifacts.apis.io/prompthero/vendors/prompthero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prompthero-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prompthero.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://prompthero.com/plans
- group: start
  title: ''
  type: Login
  url: https://prompthero.com/auth/sign-in
- group: company
  title: ''
  type: Blog
  url: https://prompthero.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prompthero
- group: auth
  href: https://artifacts.apis.io/prompthero/security/prompthero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prompthero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prompthero.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known hosts and documentation pages.
  evidence:
  - status: 0
    url: https://api.prompthero.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: PromptHero is a platform that enables users to create AI-generated images and videos by providing prompts to various AI models. It offers a gallery of tools, curated prompt collections, and subscription plans for creators and businesses. The service integrates with popular models like Stable Diffusion, Midjourney, and DALL·E, allowing users to generate visual content for marketing, design, and entertainment purposes. PromptHero also provides community features, such as sharing prompts and exploring trending creations, fostering a collaborative environment for AI art enthusiasts.
image: https://prompthero.com/og-image.jpg
layout: provider
modified: '2026-12-17'
name: PromptHero
nav: Providers
network: true
overview: 'PromptHero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Community, Subscription, and Prompt Marketplace.


  PromptHero''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: PromptHero Plans Pricing
  plan_count: 3
  slug: prompthero-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 17.9
      score: 10.7
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PromptHero Domain Security
  slug: prompthero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prompthero
tags:
- Artificial Intelligence
- Image Generation
- Community
- Subscription
- Prompt Marketplace
website: https://prompthero.com
---
