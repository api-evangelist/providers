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
  type: BlogRSS
  url: https://www.biocatch.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.biocatch.com/
- group: company
  title: ''
  type: Blog
  url: https://www.biocatch.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.biocatch.com/customer-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biocatch.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biocatch.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.biocatch.com/trust
- group: design
  href: https://artifacts.apis.io/biocatch/conformance/biocatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/biocatch-conformance.yml
- group: auth
  href: https://artifacts.apis.io/biocatch/security/biocatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biocatch-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/biocatch/terms/biocatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biocatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biocatch/privacy/biocatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biocatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biocatch/compliance/biocatch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/biocatch-compliance.yml
- group: other
  href: https://artifacts.apis.io/biocatch/eligibility/biocatch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biocatch-eligibility.yml
created: '2026-07-17'
description: BioCatch is a financial-fraud and financial-crime prevention platform that uses behavioral intelligence — analyzing how people physically interact with their devices — to detect threats that static rules and device recognition miss. The platform monitors account-opening fraud, account takeover, social-engineering scams, mule accounts, and money-laundering networks across the digital banking session. Marquee products include BioCatch Connect (the core telemetry and behavioral-analysis platform), Scams360, BioCatch Trust (an inter-bank fraud intelligence network), DeviceIQ / DeviceIQai device-trust assessment, mule and account-takeover protection, and Strong Customer Authentication. Integration is delivered under contract through platform components such as the Push API, Align SDK, Link, Fuse, the Insights Query Engine, and Rule Manager; developer documentation lives behind a login at docs.biocatch.com rather than a public developer portal. BioCatch serves 350+ global retail banks,
  protects over 680 million accounts, and analyzes roughly 18 billion sessions monthly.
image: https://www.biocatch.com/hubfs/2020%20Rebrand/branding/favicon-color.png
layout: provider
modified: '2026-10-06'
name: BioCatch
nav: Providers
network: true
overview: 'BioCatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Fraud Prevention, Behavioral Biometrics, and Financial Crime.


  BioCatch''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 20.4
      score: 15.8
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biocatch/biocatch-2026-07-25T203032.png
security:
- kind: domain-security
  name: BioCatch Domain Security
  slug: biocatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biocatch
tags:
- Company
- Security
- Fraud Prevention
- Behavioral Biometrics
- Financial Crime
- Identity
- Banking
website: https://www.biocatch.com/
---
