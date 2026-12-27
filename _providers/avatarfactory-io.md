---
access_model:
  confidence: medium
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/avatarfactory-io/plans/avatarfactory-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avatarfactory-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/avatarfactory-io/changelog/avatarfactory-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avatarfactory-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/avatarfactory-io/llms/avatarfactory-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avatarfactory-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/avatarfactory-io/well-known/avatarfactory-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avatarfactory-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/avatarfactory-io/hosts/avatarfactory-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avatarfactory-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/avatarfactory-io/vendors/avatarfactory-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avatarfactory-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://avatarfactory.io/changelog
- group: auth
  href: https://artifacts.apis.io/avatarfactory-io/security/avatarfactory-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avatarfactory-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avatarfactory.io/
- group: docs
  title: ''
  type: Documentation
  url: https://avatarfactory.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://avatarfactory.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://avatarfactory.io/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avatarfactory.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avatarfactory.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.avatarfactory.io/register
- group: start
  title: ''
  type: GettingStarted
  url: https://avatarfactory.io/help/getting-started
- group: commercial
  href: https://artifacts.apis.io/avatarfactory-io/terms/avatarfactory-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avatarfactory-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avatarfactory-io/privacy/avatarfactory-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avatarfactory-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avatarfactory-io/eligibility/avatarfactory-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avatarfactory-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avatarfactory-io/ai-preferences/avatarfactory-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avatarfactory-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avatarfactory-io/data-license/avatarfactory-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avatarfactory-io-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: AvatarFactory provides a platform but does not publish a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://avatarfactory.io/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: Avatar Factory provides an AI-powered platform that lets users create and monetize AI influencer avatars. Users can generate short video reels in minutes using scripts that analyze over 50 million videos. The service offers a $1 three‑day trial, monthly plans starting at $39, and a help center with guides, pricing details, and support resources.
image: https://avatarfactory.io/v2/logo-217x44-y8031.svg
layout: provider
modified: '2026-11-02'
name: Avatar Factory
nav: Providers
network: true
overview: 'Avatar Factory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Avatars, Influencer, Video, and Marketing.


  Avatar Factory''s developer surface includes changelog, documentation, pricing, support, signup flow, getting-started guide, and 15 more developer resources.'
plans:
- name: Avatar Factory Plans Pricing
  plan_count: 2
  slug: avatarfactory-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Avatar Factory Rate Limits
  slug: avatarfactory-io-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avatarfactory-io/avatarfactory-io-2026-12-08T193449.png
security:
- kind: authentication
  name: Avatar Factory Authentication
  slug: avatarfactory-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Avatar Factory Domain Security
  slug: avatarfactory-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avatarfactory-io
tags:
- Artificial Intelligence
- Avatars
- Influencer
- Video
- Marketing
- Company
website: https://avatarfactory.io/
---
