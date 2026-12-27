---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/the-brandtech-group/security/the-brandtech-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-brandtech-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thebrandtechgroup.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://trypencil.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.trypencil.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.trypencil.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.trypencil.com/en/
- group: company
  title: ''
  type: Blog
  url: https://trypencil.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thebrandtechgroup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trypencil.com/legals/pencil-pro-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thebrandtechgroup.com/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.trypencil.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trypencil.com/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/the-brandtech-group-stock
- group: agent
  href: https://artifacts.apis.io/the-brandtech-group/llms/the-brandtech-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-brandtech-group-llms.txt
- group: commercial
  href: https://artifacts.apis.io/the-brandtech-group/plans/the-brandtech-group-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-brandtech-group-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-brandtech-group/rate-limits/the-brandtech-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-brandtech-group-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/the-brandtech-group/lifecycle/the-brandtech-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-brandtech-group-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/the-brandtech-group/changelog/the-brandtech-group-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/the-brandtech-group-changelog.yml
- group: design
  href: https://artifacts.apis.io/the-brandtech-group/conformance/the-brandtech-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-brandtech-group-conformance.yml
- group: auth
  href: https://artifacts.apis.io/the-brandtech-group/conformance/the-brandtech-group-conformance.yml
  title: ''
  type: Compliance
  url: conformance/the-brandtech-group-conformance.yml
- group: build
  href: https://artifacts.apis.io/the-brandtech-group/packages/the-brandtech-group-packages.yml
  title: ''
  type: Packages
  url: packages/the-brandtech-group-packages.yml
- group: commercial
  href: https://artifacts.apis.io/the-brandtech-group/terms/the-brandtech-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-brandtech-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-brandtech-group/privacy/the-brandtech-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-brandtech-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-brandtech-group/eligibility/the-brandtech-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-brandtech-group-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-brandtech-group/ai-preferences/the-brandtech-group-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-brandtech-group-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/the-brandtech-group/data-license/the-brandtech-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-brandtech-group-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: The Brandtech Group sells agency services and one end-user SaaS product (Pencil) and runs no developer program at all — trypencil.com/openapi.json 404s, app.trypencil.com, pro.trypencil.com and cn.trypencil.com answer every spec, GraphQL and /.well-known path with the same 3,480-byte React shell, and the one production API host in the group, api.acorn-i.com, is an AWS API Gateway that returns "Missing Authentication Token" on its root with no documentation, sign-up or key issuance published anywhere.
  evidence:
  - status: 404
    url: https://trypencil.com/openapi.json
  - status: 200
    url: https://app.trypencil.com/openapi.json
  - status: 403
    url: https://api.acorn-i.com/openapi.json
  - status: 404
    url: https://trypencil.com/.well-known/agent-card.json
  - status: 200
    url: https://trypencil.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-30'
description: 'The Brandtech Group is a privately held marketing and marketing-technology holding group founded in 2015 by former Havas CEO David Jones as You & Mr Jones and renamed in 2022. It positions itself as a generative-AI marketing group and operates a portfolio of wholly owned brands rather than a single product: Oliver (in-house agency), Jellyfish (digital and performance marketing), Pencil (a generative-AI creative platform for ad copy, image and video), Acorn-i (Amazon and ecommerce retail-media analytics), fifty-five and DP6 (data and marketing science), Collectively (creator and influencer marketing), Mobkoi, Gravity Road, Mofilm and Brandtech Consulting. Its customer-facing software surface is Pencil, a SaaS platform that orchestrates third-party generative-AI models (OpenAI, Google, Adobe, Runway, Bria) and pushes creative into Meta, TikTok, YouTube, Google Display, DV360 and LinkedIn. The group publishes no developer portal, no OpenAPI or other machine-readable contract,
  and no public API keys or SDKs; integration is delivered through the products themselves and through partner connectors.'
image: https://thebrandtechgroup.com/apple-touch-icon.png
layout: provider
modified: '2026-08-30'
name: The Brandtech Group
nav: Providers
network: true
overview: 'The Brandtech Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Generative AI, and Creative.


  The Brandtech Group''s developer surface includes pricing, signup flow, support, engineering blog, changelog, and 21 more developer resources.'
plans:
- name: The Brandtech Group Plans Pricing
  plan_count: 3
  slug: the-brandtech-group-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: The Brandtech Group Rate Limits
  slug: the-brandtech-group-rate-limits
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 17.9
      score: 18.6
      weight: 0.15
    base: 29.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 29.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-brandtech-group/the-brandtech-group-2026-09-02T163330.png
security:
- kind: domain-security
  name: The Brandtech Group Domain Security
  slug: the-brandtech-group-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: The Brandtech Group Trust Center
  slug: the-brandtech-group-trust-center
  summary_line: SOC 2 Type II
slug: the-brandtech-group
tags:
- Company
- Marketing
- Advertising
- Generative AI
- Creative
- Marketing Technology
- Retail Media
- Analytics
- Agency
website: https://thebrandtechgroup.com/
---
