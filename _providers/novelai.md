---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: NovelAI Agentic Access
  operation_count: 52
  slug: novelai-agentic-access
  summary_line: 52 operations · 35 acting
api_count: 1
apis:
- description: NovelAI API provides programmatic access to AI image generation and text generation capabilities.
  name: NovelAI API
  slug: novelai
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The /ai/ API from NovelAI — 9 operation(s) for /ai/.
  name: NovelAI /ai/ API
  slug: novelai-ai-api
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The /ai/module/ API from NovelAI — 3 operation(s) for /ai/module/.
  name: NovelAI /ai/module/ API
  slug: novelai-ai-module-api
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The / API from NovelAI — 1 operation(s) for /.
  name: NovelAI / API
  slug: novelai-default-api
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The /user/ API from NovelAI — 28 operation(s) for /user/.
  name: NovelAI /user/ API
  slug: novelai-user-api
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The /user/subscription/ API from NovelAI — 2 operation(s) for /user/subscription/.
  name: NovelAI /user/subscription/ API
  slug: novelai-user-subscription-api
artifact_total: 20
collections:
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /ai/ API
  slug: open-novelai-ai-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /ai/module/ API
  slug: open-novelai-ai-module-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ / API
  slug: open-novelai-default-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /user/ API
  slug: open-novelai-user-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /user/subscription/ API
  slug: open-novelai-user-subscription-api
- collection_type: open
  name: NovelAI Primary API
  slug: open-novelai
common:
- group: commercial
  href: https://artifacts.apis.io/novelai/plans/novelai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novelai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novelai/rate-limits/novelai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novelai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/novelai/finops/novelai-finops.yml
  title: ''
  type: FinOps
  url: finops/novelai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://novelai.net/stories
- group: other
  href: https://artifacts.apis.io/novelai/capabilities/novelai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/novelai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/novelai/agentic-access/novelai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/novelai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/novelai/security/novelai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/novelai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/novelai/security/novelai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novelai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/novelai/authentication/novelai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novelai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NovelAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novelaitechnologies
- group: company
  title: ''
  type: Website
  url: https://novelai.net/
created: '2024-07-02'
description: NovelAI is a monthly subscription service for AI-assisted image generation, storytelling, or simply a LLM powered sandbox for your imagination.
finops:
- has_sources: false
  method: generated
  name: NovelAI Finops
  primary_unit: request
  service_category: API
  slug: novelai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novelai.png
layout: provider
modified: '2026-10-06'
name: NovelAI
nav: Providers
network: true
overview: 'NovelAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including /ai/ API, /ai/module/ API, / API, and 3 more. Tagged areas include Artificial Intelligence, Image Generation, LLM, and Storytelling.


  The NovelAI catalog on APIs.io includes 1 Spectral governance ruleset.


  NovelAI''s developer surface includes engineering blog, authentication, and 10 more developer resources.'
plans:
- name: NovelAI Plans Pricing
  plan_count: 3
  slug: novelai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: NovelAI Rate Limits
  slug: novelai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: NovelAI API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 6
  slug: novelai-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 17.9
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 27.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.5
    catalog_earned_first_party: 0.0
    catalog_gap: 82.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 51.5
    developer_ergonomics: 23.8
    discoverability: 39.3
    operational_transparency: 21.4
  previous_composite: 29.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/novelai/novelai-2026-06-20T190437.png
security:
- kind: authentication
  name: NovelAI Authentication
  slug: novelai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NovelAI Domain Security
  slug: novelai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: NovelAI Vulnerability Disclosure
  slug: novelai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: novelai
tags:
- Artificial Intelligence
- Image Generation
- LLM
- Storytelling
website: https://novelai.net/
---
