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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bloopo-ai/llms/bloopo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloopo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/bloopo-ai/well-known/bloopo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloopo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloopo-ai/hosts/bloopo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloopo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloopo-ai/vendors/bloopo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloopo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloopo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloopo.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://mcp.bloopo.ai/login
- group: auth
  href: https://artifacts.apis.io/bloopo-ai/security/bloopo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloopo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloopo.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.bloopo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://bloopo.ai/mcp
- group: company
  title: ''
  type: Blog
  url: https://bloopo.ai/blog
- group: commercial
  href: https://artifacts.apis.io/bloopo-ai/terms/bloopo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloopo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloopo-ai/privacy/bloopo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloopo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloopo-ai/eligibility/bloopo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloopo-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloopo-ai/ai-preferences/bloopo-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloopo-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloopo-ai/data-license/bloopo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloopo-ai-data-license.yml
created: '2026-11-02'
description: Bloopo is an AI‑powered creative teammate that lives in Slack, browsers and other tools. It turns brief text prompts into images, video and sound, offering 100 free credits on sign‑up with no credit‑card required. Users can generate marketing assets, product shots and collaborative media directly within their workflow, accelerating creative production.
image: https://bloopo.ai/og.png
layout: provider
modified: '2026-11-02'
name: Bloopo
nav: Providers
network: true
overview: 'Bloopo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Creative, Collaboration, Marketing, and Image Generation.


  Bloopo''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.67
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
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
  name: Bloopo Domain Security
  slug: bloopo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloopo-ai
tags:
- Artificial Intelligence
- Creative
- Collaboration
- Marketing
- Image Generation
- Company
website: https://bloopo.ai/
---
