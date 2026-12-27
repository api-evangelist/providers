---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/augenix-ai/llms/augenix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/augenix-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/augenix-ai/well-known/augenix-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/augenix-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/augenix-ai/hosts/augenix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/augenix-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/augenix-ai/vendors/augenix-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/augenix-ai-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://augenix.ai/blog
- group: auth
  href: https://artifacts.apis.io/augenix-ai/security/augenix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augenix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://augenix.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://augenix.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://augenix.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://augenix.ai/support
- group: commercial
  href: https://artifacts.apis.io/augenix-ai/terms/augenix-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/augenix-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/augenix-ai/privacy/augenix-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/augenix-ai-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.augenix.ai/mcp
  - status: 403
    url: https://augenix.ai/mcp
  - status: 403
    url: https://app.augenix.ai/mcp
  - status: 200
    url: https://augenix.ai/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: Augenix AI provides free, AI‑generated professional websites for local service businesses such as plumbers, electricians, HVAC, landscapers, and painters. Users answer a brief questionnaire and receive a multi‑page site in minutes, with optional paid hosting and custom branding. The platform also offers workflow automations, AI agents, dashboards, and custom applications to help small businesses manage leads and online presence.
layout: provider
modified: '2026-11-02'
name: Augenix AI
nav: Providers
network: true
overview: 'Augenix AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Small Business, Local Services, and Free Tier.


  Augenix AI''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augenix-ai/augenix-ai-2026-12-08T193257.png
security:
- kind: domain-security
  name: Augenix AI Domain Security
  slug: augenix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: augenix-ai
tags:
- Artificial Intelligence
- Website Builder
- Small Business
- Local Services
- Free Tier
website: https://augenix.ai/
---
