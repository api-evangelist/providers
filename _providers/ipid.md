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
  url: https://ipid.tech/
- group: start
  title: ''
  type: Login
  url: https://customers.ipid.app/
- group: start
  title: ''
  type: SignUp
  url: https://ipid.tech/demo
- group: company
  title: ''
  type: Blog
  url: https://ipid.tech/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://ipid.tech/blog/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipid.tech/privacy-policy
- group: design
  href: https://artifacts.apis.io/ipid/conformance/ipid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipid-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ipid/security/ipid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipid-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ipid/llms/ipid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipid-llms.txt
- group: other
  href: https://artifacts.apis.io/ipid/privacy/ipid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ipid-privacy-policy.yml
created: '2026-07-17'
description: iPiD (International Payments Identity) is a fintech providing real-time Know Your Payee (KYP) verification for cross-border and domestic payments. Its single, payment-rail-agnostic API lets banks, PSPs, and corporates validate bank account ownership and match payee names before funds move, reducing authorized push payment (APP) fraud, business email compromise losses, and failed transactions. Products include iPiD Validate (global payee / bank account verification with name-matching), iPiD Node (a scheme-compliance layer for EU Verification of Payee, UK Confirmation of Payee, FATF Recommendation 16, and US Nacha), and a Payment Agent agentic verification layer. Founded in 2021, iPiD is backed by QED Investors, Monk's Hill Ventures, Quona Capital, Jungle Ventures, Saison Capital, and others. Public API access is gated behind a sales/demo process; no machine-readable specification is published publicly.
image: https://cdn.prod.website-files.com/671607cea138e254fd48e8d9/67ab60b9e870b0fa20a47754_iPiD%20256%20Webclip.png
layout: provider
modified: '2026-07-19'
name: Ipid
nav: Providers
network: true
overview: 'Ipid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fraud Prevention, Identity Verification, and Compliance.


  Ipid''s developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 19.5
      score: 9.7
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipid/ipid-2026-07-25T222831.png
security:
- kind: domain-security
  name: Ipid Domain Security
  slug: ipid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ipid
tags:
- Company
- Payments
- Fraud Prevention
- Identity Verification
- Compliance
- Cross-Border Payments
- Know Your Payee
- Fintech
- Bank Account Verification
website: https://ipid.tech/
---
