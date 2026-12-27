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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Ozor video generation platform, referenced on the developer page.
  name: Ozor API
  slug: ozor-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ozor-ai/plans/ozor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ozor-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ozor-ai/llms/ozor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ozor-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ozor-ai/well-known/ozor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ozor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ozor-ai/hosts/ozor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ozor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ozor-ai/vendors/ozor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ozor-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ozor.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ozor.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ozor.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.ozor.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.ozor.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ozor.ai/use-cases/employee-onboarding
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ozor.ai\
- group: auth
  href: https://artifacts.apis.io/ozor-ai/security/ozor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ozor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ozor.ai/
coverage:
  checked: '2026-11-20'
  detail: OpenAPI spec at https://api.ozor.ai/openapi.json describes a different product (CutFlow Backend) and lacks ownership evidence for Ozor AI.
  evidence:
  - status: 200
    url: https://api.ozor.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Ozor is an AI-powered video generation platform that transforms documents, presentations, and text into polished animated videos in minutes. It serves use cases such as employee onboarding, training, product explainer videos, sales and marketing content, e‑commerce promotions, and startup launch teasers. The service leverages proprietary AI models to automate scene creation, narration, and editing, enabling teams to quickly produce professional video assets without prior video‑editing expertise.
image: https://www.ozor.ai/og-image.png
layout: provider
modified: '2026-11-20'
name: Ozor
nav: Providers
network: true
overview: 'Ozor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Generation, Automation, Software-as-a-Service, and Marketing.


  Ozor''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: Ozor Plans Pricing
  plan_count: 5
  slug: ozor-ai-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.66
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
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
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
  name: Ozor Domain Security
  slug: ozor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ozor-ai
tags:
- Artificial Intelligence
- Video Generation
- Automation
- Software-as-a-Service
- Marketing
website: https://ozor.ai/
---
