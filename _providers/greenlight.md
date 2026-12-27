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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://greenlight.com
- group: company
  title: ''
  type: Blog
  url: https://greenlight.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://greenlight.com/plans
- group: operate
  title: ''
  type: Support
  url: https://help.greenlight.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greenlight.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.greenlight.com/policies
- group: auth
  href: https://artifacts.apis.io/greenlight/security/greenlight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/greenlight-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.greenlight.com/
- group: design
  href: https://artifacts.apis.io/greenlight/conformance/greenlight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greenlight-conformance.yml
- group: auth
  href: https://artifacts.apis.io/greenlight/security/greenlight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/greenlight-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.greenlight.com/
- group: auth
  href: https://artifacts.apis.io/greenlight/security/greenlight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greenlight-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://greenlight.com/blog/parents-guide-to-chores-and-allowances
- group: docs
  title: ''
  type: Documentation
  url: https://help.greenlight.com/
- group: commercial
  href: https://artifacts.apis.io/greenlight/terms/greenlight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greenlight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greenlight/privacy/greenlight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greenlight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greenlight/eligibility/greenlight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greenlight-eligibility.yml
created: '2026-07-17'
description: Greenlight is a family-focused financial technology company offering a debit card and mobile banking app built for parents, kids, and teens. The platform pairs parental controls, allowance and chore automation, savings goals, and investing (from $1) with financial-literacy education. Greenlight is a financial technology company, not a bank; banking services are provided through partner banks such as Community Federal Savings Bank. It is backed by a16z and Bond Capital. Greenlight publishes no public developer API or developer portal; this profile captures the company's public identity, security/compliance posture, and trust surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greenlight.png
layout: provider
modified: '2026-07-19'
name: Greenlight
nav: Providers
network: true
overview: 'Greenlight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Family Finance, Banking, and Debit Cards.


  Greenlight''s developer surface includes engineering blog, pricing, support, documentation, and 13 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    base: 20.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greenlight/greenlight-2026-07-25T220312.png
security:
- kind: domain-security
  name: Greenlight Domain Security
  slug: greenlight-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Greenlight Vulnerability Disclosure
  slug: greenlight-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
- kind: trust-center
  name: Greenlight Trust Center
  slug: greenlight-trust-center
  summary_line: SOC 2 Type 2, PCI DSS v4.0.1, NIST CSF
slug: greenlight
tags:
- Company
- Fintech
- Family Finance
- Banking
- Debit Cards
- Kids Banking
- Investing
- Financial Literacy
- Payments
- Mobile App
- Education
website: https://greenlight.com
---
