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
  url: http://missionlane.com
- group: operate
  title: ''
  type: Support
  url: https://support.missionlane.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://medium.com/mission-lane-tech-blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/missionlane
- group: start
  title: ''
  type: Login
  url: https://dashboard.missionlane.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.missionlane.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.missionlane.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/mission-lane/security/mission-lane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mission-lane-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mission-lane/terms/mission-lane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mission-lane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mission-lane/privacy/mission-lane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mission-lane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mission-lane/eligibility/mission-lane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mission-lane-eligibility.yml
created: '2026-07-17'
description: Mission Lane is a consumer fintech founded in 2018 that offers the Mission Lane Visa credit card (issued by WebBank) to help millions of Americans with limited or rebuilding credit gain access to transparent, fair credit. Operating as a remote-first company backed by QED Investors, it combines modern data science and machine-learning underwriting with the discipline of an established financial institution, and partners with Plaid for open-finance connectivity. Mission Lane provides a mobile app and a web account dashboard for cardholders but does not publish a public developer API, OpenAPI specification, or partner API program; its engineering surface (BentoML model services, MLOps tooling) is internal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mission-lane.png
layout: provider
modified: '2026-07-20'
name: Mission Lane
nav: Providers
network: true
overview: 'Mission Lane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Credit Cards, Fintech, and Consumer Finance.


  Mission Lane''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mission-lane/mission-lane-2026-08-07T183750.png
security:
- kind: domain-security
  name: Mission Lane Domain Security
  slug: mission-lane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mission-lane
tags:
- Company
- Credit
- Credit Cards
- Fintech
- Consumer Finance
- Financial Services
- Lending
- Payments
website: http://missionlane.com
---
