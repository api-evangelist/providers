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
- group: other
  href: https://artifacts.apis.io/skyflag/hosts/skyflag-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skyflag-hosts.yml
- group: build
  href: https://artifacts.apis.io/skyflag/integrations/skyflag-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skyflag-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/skyflag/security/skyflag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyflag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skyflag.info/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skyflag.info/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skyfall.co.jp/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://skyflag.info/contact/
- group: other
  title: ''
  type: CaseStudies
  url: https://skyflag.info/case-post/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://skyfall.co.jp/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: skyflag.info publishes no developer docs, SDK, spec or llms.txt; its only integration material ("ご導入までのスケジュール", implementation overview) sits behind the 資料ダウンロード lead form and a contact form, with onboarding handled by an assigned consultant.
  evidence:
  - status: 200
    url: https://skyflag.info/docs/monetize/
  - status: 200
    url: https://skyflag.info/document-download/
  - status: 404
    url: https://skyflag.info/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-21'
description: SKYFLAG is a reward marketing platform operated by Skyfall Inc. (株式会社Skyfall, Tokyo) that delivers offerwall, recommend-reward and survey-reward ad formats inside partner apps and web services. Publishers use SKYFLAG Monetization to earn ad revenue while users earn in-app currency or rewards for completing advertiser offers; advertisers use SKYFLAG Ads for reward-based user acquisition, and SKYFLAG Research runs survey-based market research. Integration materials are distributed through a document download and contact form rather than public developer documentation.
layout: provider
modified: '2026-12-24'
name: SKYFLAG
nav: Providers
network: true
overview: SKYFLAG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Offerwall, Reward Marketing, and Mobile Monetization.
random_paper: 33
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SKYFLAG Domain Security
  slug: skyflag-domain-security
  summary_line: TLSv1.3
slug: skyflag
tags:
- Company
- Advertising
- Offerwall
- Reward Marketing
- Mobile Monetization
- User Acquisition
- Japan
website: https://skyflag.info/
---
