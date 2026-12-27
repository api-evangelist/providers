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
- group: company
  title: ''
  type: Website
  url: https://www.electric.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://electric.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://electric.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://electric.ai/feed
- group: operate
  title: ''
  type: Support
  url: https://support.electric.ai
- group: start
  title: ''
  type: Login
  url: https://my.electric.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://electric.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://electric.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.electric.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/electricai
- group: auth
  href: https://artifacts.apis.io/electric/security/electric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electric-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/electric/terms/electric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/electric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/electric/privacy/electric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/electric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/electric/eligibility/electric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/electric-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/electric/ai-preferences/electric-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/electric-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/electric/data-license/electric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/electric-data-license.yml
created: '2026-07-17'
description: 'Electric (Electric AI) is an IT and security management platform for small and medium-sized businesses, consolidating device management, application and SaaS management, security posture monitoring with automatic remediation, and employee onboarding/offboarding into a single platform that requires no in-house IT skills and syncs with HR systems. Founded in New York and backed by Bessemer Venture Partners, Electric bundles partner tooling (JumpCloud MDM/SSO, Keeper, ThreatDown, Harmony Email, Perimeter81 VPN, Drata) behind an AI-powered IT Hub, help desk, and hardware procurement service. It is not a developer-API company: there is no public developer portal, API reference, or SDKs at this time. This profile was surfaced as a Bessemer portfolio company and enriched from Electric''s public web surface.'
image: https://electric.ai/wp-content/uploads/Metadata-Home-Page.jpg
layout: provider
modified: '2026-07-19'
name: Electric
nav: Providers
network: true
overview: 'Electric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, IT Management, IT Security, and Device Management.


  Electric''s developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 18.3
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
screenshot: https://apis.io/screenshots/electric/electric-2026-07-25T213101.png
security:
- kind: domain-security
  name: Electric Domain Security
  slug: electric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electric
tags:
- Company
- Cloud
- IT Management
- IT Security
- Device Management
- MDM
- SaaS Management
- Endpoint Security
- Small Business
website: https://www.electric.ai/
---
