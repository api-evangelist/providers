---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
- group: build
  href: https://artifacts.apis.io/influence-mobile/integrations/influence-mobile-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/influence-mobile-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/developer-tools/getting-started/getting-a-trial-or-sponsored-account-for-development/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: other
  href: https://artifacts.apis.io/influence-mobile/hosts/influence-mobile-hosts.yml
  title: ''
  type: Hosts
  url: hosts/influence-mobile-hosts.yml
- group: other
  href: https://artifacts.apis.io/influence-mobile/vendors/influence-mobile-vendors.yml
  title: ''
  type: Vendors
  url: vendors/influence-mobile-vendors.yml
- group: auth
  href: https://artifacts.apis.io/influence-mobile/security/influence-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influence-mobile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.influencemobile.com/
- group: company
  title: ''
  type: About
  url: https://www.influencemobile.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.influencemobile.com/contact
- group: operate
  title: ''
  type: Support
  url: https://influencemobile.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.influencemobile.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.influencemobile.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.influencemobile.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/influencemobile
- group: commercial
  href: https://artifacts.apis.io/influence-mobile/terms/influence-mobile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/influence-mobile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/influence-mobile/privacy/influence-mobile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/influence-mobile-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/influence-mobile/eligibility/influence-mobile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/influence-mobile-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/influence-mobile/ai-preferences/influence-mobile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/influence-mobile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/influence-mobile/data-license/influence-mobile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/influence-mobile-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: influencemobile.com has no developer docs, API reference or spec; /developers 308-redirects to the marketing page advertisers.html, which names no API, SDK or postback endpoint, api.influencemobile.com does not resolve (NXDOMAIN), and the influencemobile GitHub org holds only third-party forks with no contract files.
  evidence:
  - status: 308
    url: https://www.influencemobile.com/developers
  - status: 200
    url: https://www.influencemobile.com/advertisers.html
  - status: 404
    url: https://www.influencemobile.com/openapi.json
  - status: 404
    url: https://www.influencemobile.com/swagger.json
  - status: 404
    url: https://www.influencemobile.com/docs
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: Influence Mobile is a rewarded-play mobile user-acquisition company that runs its Pull platform, which pays players cash and gift cards funded by mobile-gaming advertisers and helps game developers acquire and retain players while giving brands and creators a reward program for their audiences. Founded in 2012 as Affinity Influencing Systems, it serves app developers, brands and players; it publishes no public developer API documentation.
image: https://www.influencemobile.com/assets/logo-horizontal.png
layout: provider
modified: '2026-10-28'
name: Influence Mobile
nav: Providers
network: true
overview: 'Influence Mobile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Gaming, Advertising, Data Platform, Player Acquisition, and Rewarded Play.


  Influence Mobile''s developer surface includes getting-started guide, documentation, support, and 16 more developer resources.'
plans:
- name: Influence Mobile Plans Pricing
  plan_count: 0
  slug: influence-mobile-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Influence Mobile Rate Limits
  slug: influence-mobile-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.46
  coverage:
    artifact_dirs: 26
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
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/influence-mobile/influence-mobile-2026-11-03T133757.png
security:
- kind: authentication
  name: Influence Mobile Authentication
  slug: influence-mobile-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Influence Mobile Domain Security
  slug: influence-mobile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: influence-mobile
tags:
- Mobile Gaming
- Advertising
- Data Platform
- Player Acquisition
- Rewarded Play
- User Acquisition
- Loyalty Rewards
website: https://www.influencemobile.com/
---
