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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.getkale.com
- group: company
  title: ''
  type: Blog
  url: https://www.getkale.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.getkale.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.getkale.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getkale.com/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getkale.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/kale/security/kale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kale-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kale/terms/kale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kale/privacy/kale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kale/eligibility/kale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kale-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kale/ai-preferences/kale-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kale-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kale/data-license/kale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kale-data-license.yml
created: '2026-07-17'
description: Kale (operated by Palette Technologies, Inc., dba Kale) is a creator-rewards and user-generated-content marketplace that connects social-media content creators with brands. Creators join brand challenges and tournaments, post authentic sponsored content about products they use, and earn cash, merchandise, and perks; brands source authentic UGC and micro-influencer marketing at scale. The platform is delivered through the getkale.com and kalecard.com web apps and native iOS/Android apps, with a merchant network spanning consumer brands such as Chili's, Planet Fitness, Urban Outfitters, DoorDash, Southwest, and Starbucks. Kale is backed by Forerunner Ventures. No public developer/API surface is published; this profile captures the company's public identity and security posture.
image: https://framerusercontent.com/images/cGDleoOfJhKqs6pk1CSNHfWDpng.png
layout: provider
modified: '2026-07-19'
name: Kale
nav: Providers
network: true
overview: 'Kale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Creator Economy, User Generated Content, and Influencer Marketing.


  Kale''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 10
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kale/kale-2026-07-25T223431.png
security:
- kind: domain-security
  name: Kale Domain Security
  slug: kale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kale
tags:
- Company
- Fintech
- Creator Economy
- User Generated Content
- Influencer Marketing
- Rewards
- Social Media
- Marketing
website: https://www.getkale.com
---
