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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Four Walls Whiskey providing product and brand data.
  name: Four Walls Whiskey GraphQL API
  slug: four-walls-whiskey-graphql-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/four-walls-whiskey/conformance/four-walls-whiskey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/four-walls-whiskey-conformance.yml
- group: agent
  href: https://artifacts.apis.io/four-walls-whiskey/llms/four-walls-whiskey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/four-walls-whiskey-llms.txt
- group: agent
  href: https://artifacts.apis.io/four-walls-whiskey/well-known/four-walls-whiskey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/four-walls-whiskey-well-known.yml
- group: other
  href: https://artifacts.apis.io/four-walls-whiskey/hosts/four-walls-whiskey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/four-walls-whiskey-hosts.yml
- group: other
  href: https://artifacts.apis.io/four-walls-whiskey/vendors/four-walls-whiskey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/four-walls-whiskey-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fourwallswhiskey.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/four-walls-whiskey/security/four-walls-whiskey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/four-walls-whiskey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fourwallswhiskey.com
- group: company
  title: ''
  type: Blog
  url: https://www.fourwallswhiskey.com/blogs/break-the-fourth-wall
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fourwallswhiskey.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fourwallswhiskey.com/policies/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.fourwallswhiskey.com/pages/our-story
- group: operate
  title: ''
  type: Support
  url: https://www.fourwallswhiskey.com/pages/faq
created: '2026-12-02'
description: Four Walls Whiskey is a craft whiskey brand based in the United States, offering a range of Irish‑American style whiskeys. The company focuses on small‑batch production, community engagement, and a distinctive brand experience that blends traditional whiskey heritage with modern storytelling. Their online presence includes a storefront, blog, and detailed product information, reflecting a commitment to transparency and consumer education.
image: http://www.fourwallswhiskey.com/cdn/shop/files/RCG_Hero_Group_Photo_e5b31761-9965-45ce-beb0-4a8a6effb795.png?v=1759182537
layout: provider
modified: '2026-12-02'
name: Four Walls Whiskey
nav: Providers
network: true
overview: 'Four Walls Whiskey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Whiskey, Spirits, Gift Cards, and Store Locator.


  Four Walls Whiskey''s developer surface includes engineering blog, documentation, support, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 19.5
      score: 12.0
      weight: 0.15
    base: 15.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/four-walls-whiskey/four-walls-whiskey-2026-12-08T210618.png
security:
- kind: domain-security
  name: Four Walls Whiskey Domain Security
  slug: four-walls-whiskey-domain-security
  summary_line: TLSv1.3 · DMARC
slug: four-walls-whiskey
tags:
- Whiskey
- Spirits
- Gift Cards
- Store Locator
website: https://www.fourwallswhiskey.com
---
