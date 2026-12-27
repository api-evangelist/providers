---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 23.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://dazzle.ai/feed/
- group: auth
  href: https://artifacts.apis.io/dazzle-ai/security/dazzle-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dazzle-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dazzle.ai
- group: operate
  title: ''
  type: Support
  url: https://dazzle.ai/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dazzle.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dazzle.ai/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/dazzle-ai/terms/dazzle-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dazzle-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dazzle-ai/privacy/dazzle-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dazzle-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dazzle-ai/eligibility/dazzle-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dazzle-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dazzle-ai/ai-preferences/dazzle-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dazzle-ai-ai-preferences.yml
created: '2026-07-17'
description: 'Dazzle AI is an early-stage, pre-launch artificial intelligence company backed by Forerunner Ventures, with the stated mission of closing the gap between what people want and what they can do with AI. As of mid-2026 the product is invite-only: the public site collects waitlist sign-ups and publishes About, Jobs, Press, Support, Terms of Service, and Privacy Policy pages, but exposes no developer portal, API, documentation, or SDKs. This profile is maintained in the API Evangelist network as a lead awaiting a public API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dazzle-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.dazzle.ai over HTTP.
  name: Dazzle AI MCP Server
  slug: dazzle-ai
modified: '2026-10-06'
name: Dazzle AI
nav: Providers
network: true
overview: 'Dazzle AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Consumer, and Pre-Launch.


  Dazzle AI''s developer surface includes support and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 43.3
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/dazzle-ai/dazzle-ai-2026-07-25T211450.png
security:
- kind: domain-security
  name: Dazzle AI Domain Security
  slug: dazzle-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dazzle-ai
tags:
- Company
- Artificial Intelligence
- Consumer
- Pre-Launch
website: https://dazzle.ai
---
