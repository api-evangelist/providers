---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Doodles Webhooks
  slug: doodles-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/doodles/plans/doodles-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doodles-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doodles/rate-limits/doodles-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doodles-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/doodles/security/doodles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doodles-domain-security.yml
- group: build
  href: https://artifacts.apis.io/doodles/packages/doodles-packages.yml
  title: ''
  type: Packages
  url: packages/doodles-packages.yml
- group: build
  href: https://artifacts.apis.io/doodles/packages/doodles-packages.yml
  title: ''
  type: SDKs
  url: packages/doodles-packages.yml
- group: design
  href: https://artifacts.apis.io/doodles/asyncapi/doodles-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/doodles-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/doodles/authentication/doodles-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doodles-authentication.yml
- group: design
  href: https://artifacts.apis.io/doodles/conventions/doodles-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doodles-conventions.yml
- group: design
  href: https://artifacts.apis.io/doodles/conformance/doodles-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doodles-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doodles/llms/doodles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doodles-llms.txt
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Doodles/webhook-example
- group: company
  title: ''
  type: Website
  url: https://www.doodles.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Doodles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doodles.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doodles.app/legal/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/doodles-stock
- group: commercial
  href: https://artifacts.apis.io/doodles/terms/doodles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doodles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doodles/privacy/doodles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doodles-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doodles/eligibility/doodles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doodles-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doodles/ai-preferences/doodles-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doodles-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doodles/data-license/doodles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doodles-data-license.yml
created: '2026-08-12'
description: Doodles is a Web3-native entertainment and media company built around the 10,000-piece Doodles NFT collection launched on Ethereum in 2021 by artist Scott Martin (Burnt Toast) with Evan Keast and Jordan Castro. Doodles, LLC has since grown into a character-IP and animation business — it acquired the Emmy-nominated animation studio Golden Wolf, ships the Stoodio avatar app, the DOOD token, the Prism image model trained on Doodles-owned IP, and DreamNet, an onchain worldbuilding and storytelling layer. Doodles publishes no public REST API or developer portal; its machine-readable developer surface is limited to two first-party open-source npm libraries for the Flow blockchain (@doodlesteam/floo and @doodlesteam/flooks) and a signed outbound webhook integration contract published as a reference server on its GitHub organization.
image: https://avatars.githubusercontent.com/u/96498387?v=4
layout: provider
modified: '2026-08-12'
name: Doodles
nav: Providers
network: true
overview: 'Doodles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NFT, Web3, Blockchain, and Entertainment.


  The Doodles catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Doodles'' developer surface includes authentication and 20 more developer resources.'
plans:
- name: Doodles Plans Pricing
  plan_count: 0
  slug: doodles-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Doodles Rate Limits
  slug: doodles-rate-limits
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 25.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.21
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 25.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doodles/doodles-2026-10-11T184753.png
security:
- kind: authentication
  name: Doodles Authentication
  slug: doodles-authentication
  summary_line: hmac-signature · 1 scheme
- kind: domain-security
  name: Doodles Domain Security
  slug: doodles-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doodles
tags:
- Company
- NFT
- Web3
- Blockchain
- Entertainment
- Media
- Digital Collectibles
- Animation
- Consumer
- Webhook
website: https://www.doodles.app/
---
