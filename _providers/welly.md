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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/welly/security/welly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getwelly.com
- group: operate
  title: ''
  type: Support
  url: https://help.getwelly.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getwelly.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getwelly.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/welly/terms/welly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/welly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/welly/privacy/welly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/welly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/welly/eligibility/welly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/welly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/welly/ai-preferences/welly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/welly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/welly/data-license/welly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/welly-data-license.yml
created: '2026-07-17'
description: Welly is a health and wellness brand and Certified B Corporation that designs first aid and personal care products, best known for its patterned Flex Fabric adhesive bandages, first aid kits, hydrocolloid blemish and bug-bite patches, and antiseptic wipes. Founded to make caring for everyday cuts, scrapes, and playtime injuries more joyful, Welly sells direct-to-consumer through a Shopify storefront at getwelly.com and via national retail partners. As a consumer packaged-goods company it publishes no public developer API or documentation; this profile is maintained in the API Evangelist network as a company record enriched from its public web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/welly.png
layout: provider
modified: '2026-07-21'
name: Welly
nav: Providers
network: true
overview: 'Welly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Consumer Packaged Goods, and First Aid.


  Welly''s developer surface includes support and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.35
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/welly/welly-2026-09-02T170616.png
security:
- kind: domain-security
  name: Welly Domain Security
  slug: welly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: welly
tags:
- Company
- Health
- Wellness
- Consumer Packaged Goods
- First Aid
- Personal Care
- E-Commerce
- B Corporation
- Retail
website: https://getwelly.com
---
