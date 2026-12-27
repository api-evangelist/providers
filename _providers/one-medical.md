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
  url: https://www.onemedical.com
- group: company
  title: ''
  type: Blog
  url: https://www.onemedical.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onemedical.com/amazon-privacy-page/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onemedical.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.onemedical.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/one-medical/security/one-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-medical-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/one-medical/well-known/one-medical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/one-medical-well-known.yml
- group: other
  href: https://artifacts.apis.io/one-medical/eligibility/one-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/one-medical-eligibility.yml
created: '2026-07-17'
description: One Medical (1Life Healthcare, Inc.) is a membership-based primary care organization delivering in-person and virtual healthcare across 25+ US cities. Members pay an annual fee for same/next-day appointments, 24/7 on-demand video visits, secure provider messaging, integrated lab services, and digital health records, with most major insurance plans accepted. The company was surfaced as a portfolio company of GV (Google Ventures) and is now owned by Amazon, which offers One Medical membership to Amazon Prime members. This profile was added to the API Evangelist network as a stub for enrichment; One Medical operates a consumer healthcare site and member app and publishes no public developer API, developer portal, or /.well-known/ discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/one-medical.png
layout: provider
modified: '2026-07-20'
name: One Medical *
nav: Providers
network: true
overview: 'One Medical * is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Healthcare, Primary Care, and Telehealth.


  One Medical *''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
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
screenshot: https://apis.io/screenshots/one-medical/one-medical-2026-10-11T192532.png
security:
- kind: domain-security
  name: One Medical * Domain Security
  slug: one-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: one-medical
tags:
- Company
- Life Sciences
- Healthcare
- Primary Care
- Telehealth
- Amazon
website: https://www.onemedical.com
---
