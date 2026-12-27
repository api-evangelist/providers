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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cgtrader/well-known/cgtrader-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cgtrader-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/cgtrader/well-known/cgtrader-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cgtrader-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/cgtrader/hosts/cgtrader-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cgtrader-hosts.yml
- group: other
  href: https://artifacts.apis.io/cgtrader/vendors/cgtrader-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cgtrader-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cgtrader.com/pages/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.cgtrader.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cgtrader.com/pages/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.cgtrader.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cgtrader.com/hc/en-us/sections/360004404518-Getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.cgtrader.com/
- group: auth
  href: https://artifacts.apis.io/cgtrader/security/cgtrader-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cgtrader-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cgtrader/security/cgtrader-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cgtrader-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cgtrader.com/
- group: commercial
  href: https://artifacts.apis.io/cgtrader/terms/cgtrader-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cgtrader-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cgtrader/privacy/cgtrader-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cgtrader-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cgtrader/eligibility/cgtrader-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cgtrader-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cgtrader/ai-preferences/cgtrader-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cgtrader-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cgtrader/data-license/cgtrader-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cgtrader-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: No public API documentation or machine-readable contract is available; attempts to access https://api.cgtrader.com/mcp returned 403.
  evidence:
  - status: 403
    url: https://api.cgtrader.com/mcp
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Cgtrader operates a large online marketplace for 3D models, offering designers a platform to sell, buy, and share 3D assets for printing, rendering, and game development. The site features AI‑assisted model generation, a subscription model for frequent users, and extensive categories ranging from vehicles to characters. It serves a global community of creators and manufacturers, providing tools for model upload, licensing, and marketplace analytics.
image: https://assets.cgtrader.com/assets/branding/avatar-d9199bb4f8e1938e1bd58ba746948741ce297b4174526fa3a18eefd0d5bbc03f.jpg
layout: provider
modified: '2026-10-07'
name: Cgtrader
nav: Providers
network: true
overview: 'Cgtrader is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, 3D Models, Artificial Intelligence, and Community.


  Cgtrader''s developer surface includes support, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 19.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cgtrader/cgtrader-2026-11-03T123750.png
security:
- kind: domain-security
  name: Cgtrader Domain Security
  slug: cgtrader-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cgtrader Vulnerability Disclosure
  slug: cgtrader-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cgtrader
tags:
- Company
- Marketplace
- 3D Models
- Artificial Intelligence
- Community
website: https://www.cgtrader.com/
---
