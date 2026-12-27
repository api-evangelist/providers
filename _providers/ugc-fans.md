---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ugc-fans/mcp/ugc-fans-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ugc-fans-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/ugc-fans/plans/ugc-fans-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ugc-fans-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ugc-fans/security/ugc-fans-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ugc-fans-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ugc-fans/well-known/ugc-fans-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ugc-fans-security.txt
- group: agent
  href: https://artifacts.apis.io/ugc-fans/well-known/ugc-fans-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ugc-fans-well-known.yml
- group: other
  href: https://artifacts.apis.io/ugc-fans/hosts/ugc-fans-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ugc-fans-hosts.yml
- group: other
  href: https://artifacts.apis.io/ugc-fans/vendors/ugc-fans-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ugc-fans-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ugc.fans/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://ugc.fans/support
- group: operate
  title: ''
  type: StatusPage
  url: https://ugc.fans/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ugc.fans/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ugc.fans/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://ugc.fans/docs/mcp
- group: auth
  href: https://artifacts.apis.io/ugc-fans/security/ugc-fans-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ugc-fans-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ugc-fans/security/ugc-fans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ugc-fans-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ugc.fans/
- group: commercial
  href: https://artifacts.apis.io/ugc-fans/terms/ugc-fans-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ugc-fans-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ugc-fans/privacy/ugc-fans-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ugc-fans-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ugc-fans/eligibility/ugc-fans-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ugc-fans-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ugc-fans/ai-preferences/ugc-fans-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ugc-fans-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ugc-fans/data-license/ugc-fans-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ugc-fans-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://ugc.fans/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: ugc-fans is a platform that enables creators and fans to connect through user‑generated content. It offers tools for content sharing, monetization, and community engagement. The service provides APIs for managing user profiles, media uploads, fan interactions, and payment processing, allowing developers to integrate UGC functionality into their applications.
image: https://ugc.fans/og.png
layout: provider
modified: '2026-10-30'
name: ugc-fans
nav: Providers
network: true
overview: 'ugc-fans is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, UGC, Content Platform, and Community.


  ugc-fans'' developer surface includes support, pricing, documentation, and 18 more developer resources.'
plans:
- name: ugc-fans Plans Pricing
  plan_count: 5
  slug: ugc-fans-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ugc-fans/ugc-fans-2026-11-03T145347.png
security:
- kind: domain-security
  name: ugc-fans Domain Security
  slug: ugc-fans-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ugc-fans Vulnerability Disclosure
  slug: ugc-fans-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ugc-fans
tags:
- Company
- UGC
- Content Platform
- Community
website: https://ugc.fans/
---
