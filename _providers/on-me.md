---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/on-me/security/on-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/on-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onme.com/
- group: company
  title: ''
  type: Blog
  url: https://onme.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://onme.com/help
- group: operate
  title: ''
  type: Support
  url: mailto:support@onme.com
- group: start
  title: ''
  type: SignUp
  url: https://onme.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onme.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onme.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onmegifting
- group: commercial
  href: https://artifacts.apis.io/on-me/plans/on-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/on-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/on-me/rate-limits/on-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/on-me-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/on-me/llms/on-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/on-me-llms.txt
- group: commercial
  href: https://artifacts.apis.io/on-me/terms/on-me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/on-me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/on-me/privacy/on-me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/on-me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/on-me/eligibility/on-me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/on-me-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/on-me/ai-preferences/on-me-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/on-me-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/on-me/data-license/on-me-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/on-me-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: On Me's only API surface is a marketing page at /corporate-gift-cards/gifting-api that describes the Gifting API entirely in the future tense and offers "Talk to a specialist / Book a call" instead of a reference — there is no developer portal, no base URL, and no spec on onme.com, business.onme.com or the company GitHub org.
  evidence:
  - status: 200
    url: https://onme.com/corporate-gift-cards/gifting-api
  - status: 404
    url: https://onme.com/developers
  - status: 404
    url: https://onme.com/openapi.json
  - status: 404
    url: https://business.onme.com/openapi.json
  - status: 404
    url: https://onme.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-08-26'
description: On Me is a San Francisco digital gifting company that sells wallet-native, multi-brand eGift cards organised by hobby and interest rather than by single retailer. Founded by former Google product managers Darragh Meaney and Sitar Harel, it emerged from stealth in December 2024 with a five-year Mastercard partnership and $1.7M in pre-seed funding led by Lerer Hippeau and Focal VC. Recipients add a gift to Apple Wallet or Google Wallet and tap to pay across a curated category of brands, and senders can attach photos, video and GIFs. A business portal supports corporate gifting, campaigns and bulk sends. On Me markets a forthcoming Gifting API for programmatic rewards, incentives and webhooks, but as of this pass no public API reference, base URL, or machine-readable specification is published — access runs through a "talk to a specialist" sales conversation.
image: https://onme.com/assets/headers/onmeOpenGraphDefault.webp
layout: provider
modified: '2026-08-26'
name: On Me
nav: Providers
network: true
overview: 'On Me is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gift Cards, Digital Gifting, Corporate Gifting, and Rewards and Incentives.


  On Me''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: On Me Plans Pricing
  plan_count: 0
  slug: on-me-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: On Me Rate Limits
  slug: on-me-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.63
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/on-me/on-me-2026-09-02T150844.png
security:
- kind: domain-security
  name: On Me Domain Security
  slug: on-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: on-me
tags:
- Company
- Gift Cards
- Digital Gifting
- Corporate Gifting
- Rewards and Incentives
- Payments
- Mobile Wallet
- Employee Recognition
- Consumer
website: https://onme.com/
---
