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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/nickl/security/nickl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nickl-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nicklpass.com/blog
- group: company
  title: ''
  type: Website
  url: https://nicklpass.com/
- group: start
  title: ''
  type: SignUp
  url: https://controlpanel.nicklpass.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nicklpass.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nicklpass.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@nicklpass.com
- group: commercial
  href: https://artifacts.apis.io/nickl/terms/nickl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nickl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nickl/privacy/nickl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nickl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nickl/eligibility/nickl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nickl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nickl/ai-preferences/nickl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nickl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nickl/data-license/nickl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nickl-data-license.yml
created: '2026-07-17'
description: NICKL (Nicklpass) is a subscription management platform that bills itself as "the operating system for subscriptions." It helps organizations govern the digital tools, SaaS subscriptions, and data services their teams use by connecting identity, usage, and procurement data in one place. Capabilities include role-based governance and provisioning, usage intelligence to surface adoption and redundant spend, and coordinated procurement that aggregates demand to negotiate from real usage data. The platform integrates with Google Workspace, Microsoft 365, and Plaid, and applies AI models for insights and pricing optimization. NICKL participated in the Comcast NBCUniversal LIFT Labs Accelerator powered by Techstars. As of this enrichment pass the company publishes a marketing site and hosted control panel but no public API, developer portal, OpenAPI, SDK, or other machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nickl.png
layout: provider
modified: '2026-10-06'
name: NICKL
nav: Providers
network: true
overview: 'NICKL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Subscription Management, SaaS Management, Procurement, and Usage Intelligence.


  NICKL''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nickl/nickl-2026-08-07T185250.png
security:
- kind: domain-security
  name: NICKL Domain Security
  slug: nickl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nickl
tags:
- Company
- Subscription Management
- SaaS Management
- Procurement
- Usage Intelligence
- Governance
- Identity
- Spend Management
website: https://nicklpass.com/
---
