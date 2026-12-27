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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.meetava.com/
- group: company
  title: ''
  type: Blog
  url: https://www.meetava.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meetava.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.meetava.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.meetava.com/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meetava.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meetava.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/ava/security/ava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ava-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ava/security/ava-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ava-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.meetava.com/legal/security
- group: other
  href: https://artifacts.apis.io/ava/privacy/ava-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ava-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ava/compliance/ava-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ava-compliance.yml
- group: other
  href: https://artifacts.apis.io/ava/eligibility/ava-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ava-eligibility.yml
created: '2026-07-17'
description: Ava is a consumer financial-technology company that helps people build credit and reduce the cost of debt. Its products include the Ava Credit Builder Mastercard (a no-interest card usable at approved subscription merchants), a Save & Build secured savings loan, and rent and utility payment reporting to the three major U.S. credit bureaus (TransUnion, Equifax, Experian). Ava operates as a mobile app on a subscription model and partners with regulated banks and lenders (including Patriot Bank, N.A. and Pier Lending) to deliver its products. This profile was surfaced as a Greylock portfolio company and enriched by the API Evangelist pipeline; Ava is a consumer app and does not publish a public developer API.
image: https://cdn.prod.website-files.com/64535b38dcff96926602d822/6489585aa9277d495f50890f_Home%20%2B%20Primary.webp
layout: provider
modified: '2026-07-18'
name: Ava
nav: Providers
network: true
overview: 'Ava is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit Building, Consumer Finance, and Credit Score.


  Ava''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ava/ava-2026-07-25T201854.png
security:
- kind: domain-security
  name: Ava Domain Security
  slug: ava-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ava Trust Center
  slug: ava-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, NIST CSF
slug: ava
tags:
- Company
- Fintech
- Credit Building
- Consumer Finance
- Credit Score
- Personal Finance
- Lending
- Mobile App
website: https://www.meetava.com/
---
