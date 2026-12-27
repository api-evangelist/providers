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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.grailed.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.grailed.com
- group: operate
  title: ''
  type: Support
  url: https://support.grailed.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://www.grailed.com/users/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grailed.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grailed.com/about/privacy
- group: agent
  href: https://artifacts.apis.io/grailed/llms/grailed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grailed-llms.txt
- group: agent
  href: https://artifacts.apis.io/grailed/well-known/grailed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grailed-well-known.yml
- group: auth
  href: https://artifacts.apis.io/grailed/well-known/grailed-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grailed-security.txt
- group: auth
  href: https://artifacts.apis.io/grailed/security/grailed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grailed-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/grailed/security/grailed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grailed-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://support.grailed.com/hc/en-us/articles/30283214576013-Grailed-s-Bug-Bounty-Program
- group: commercial
  href: https://artifacts.apis.io/grailed/terms/grailed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grailed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grailed/privacy/grailed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grailed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grailed/eligibility/grailed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grailed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grailed/ai-preferences/grailed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grailed-ai-preferences.yml
created: '2026-07-17'
description: Grailed is a peer-to-peer online marketplace for buying, selling, and discovering luxury, designer, vintage, and streetwear fashion for both men and women. Founded in 2013 and owned by GOAT Group, the platform lets independent sellers list clothing, footwear, accessories, and jewelry while Grailed facilitates the transaction, offering digital listing verification by trained moderators, purchase protection on qualifying orders, secure third-party payment processing (card, PayPal, Apple Pay, Klarna), and a community trust and seller-rating system. Grailed does not publish a public developer API; it exposes a consumer web and mobile experience, an agent-facing /llms.txt, and a RFC 9116 security.txt with a bug bounty program. This profile was surfaced as a portfolio company of Index Ventures and enriched by the API Evangelist pipeline.
image: https://media-assets.grailed.com/prd/misc/-RX1V_JQQQLCZNNTDSDYB-WCAIHQG170G9OVQG?fit=crop&h=630&w=1200
layout: provider
modified: '2026-10-06'
name: Grailed
nav: Providers
network: true
overview: 'Grailed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Fashion, Marketplace, and E-Commerce.


  Grailed''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grailed/grailed-2026-07-25T220218.png
security:
- kind: domain-security
  name: Grailed Domain Security
  slug: grailed-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Grailed Vulnerability Disclosure
  slug: grailed-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: grailed
tags:
- Company
- Retail
- Fashion
- Marketplace
- E-Commerce
- Resale
- Streetwear
- Luxury
website: https://www.grailed.com
---
