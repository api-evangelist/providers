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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.cedar.com
- group: company
  title: ''
  type: Blog
  url: https://www.cedar.com/blog
- group: company
  title: ''
  type: About
  url: https://www.cedar.com/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cedar.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cedar.com/legal/terms-of-use
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/cedar/trust/tlk1ntzo9yee8y1npn3zhz
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/cedar/trust/tlk1ntzo9yee8y1npn3zhz
- group: auth
  href: https://artifacts.apis.io/cedar/security/cedar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cedar-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cedar/privacy/cedar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cedar-privacy-policy.yml
created: '2026-07-17'
description: Cedar is a healthcare financial technology company whose patient financial experience platform unifies billing, payments, insurance coverage, and support for health systems, hospitals, and clinician-services groups. Its products include Cedar Pay (pre-visit, post-visit, and financing patient payments), Cedar Cover (benefits and financial assistance, including Medicaid enrollment), Cedar Support (AI-powered patient support and call-center automation via Kora AI), and Cedar Intelligence (a proprietary AI system for personalized patient engagement). Cedar reports having served over 50 million patients and processed billions of dollars in patient payments. The company is backed by a16z, Founders Fund, QED Investors, and SV Angel. Cedar publishes no public developer API, developer portal, SDKs, or GitHub organization; this profile captures its public identity, legal, and security-posture surface.
image: https://cdn.prod.website-files.com/69386146ee2bda039fe1d40a/699ddd1897d54d564a075e3f_webclip.png
layout: provider
modified: '2026-07-18'
name: Cedar
nav: Providers
network: true
overview: 'Cedar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Payments, Revenue Cycle Management, and Health Systems.


  Cedar''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cedar/cedar-2026-07-25T204842.png
security:
- kind: domain-security
  name: Cedar Domain Security
  slug: cedar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cedar Trust Center
  slug: cedar-trust-center
  summary_line: trust center published
slug: cedar
tags:
- Company
- Healthcare
- Patient Payments
- Revenue Cycle Management
- Health Systems
- Financial Technology
- Billing
- Artificial Intelligence
website: https://www.cedar.com
---
