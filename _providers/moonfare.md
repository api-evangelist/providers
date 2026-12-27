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
  url: https://www.moonfare.com/
- group: company
  title: ''
  type: Blog
  url: https://www.moonfare.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.moonfare.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moonfare.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moonfare.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.moonfare.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.moonfare.com/security
- group: auth
  href: https://artifacts.apis.io/moonfare/security/moonfare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonfare-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moonfare/security/moonfare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moonfare-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/moonfare/conformance/moonfare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moonfare-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/moonfare/terms/moonfare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moonfare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moonfare/compliance/moonfare-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moonfare-compliance.yml
- group: other
  href: https://artifacts.apis.io/moonfare/eligibility/moonfare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moonfare-eligibility.yml
created: '2026-07-17'
description: Moonfare is a digital investment platform that gives individual professional and high-net-worth investors access to private equity and venture capital funds that were historically reserved for institutions. The platform pools investor commitments into Luxembourg-based feeder funds, applies rigorous due diligence (approving only a small fraction of screened funds), and offers products spanning direct fund investments, portfolio-of-funds, co-investments, secondaries, and open-ended funds, with a digital secondary market for institutional-style liquidity. Moonfare handles capital calls, distributions, reporting, and administration through a technology-enabled onboarding and portfolio experience. Moonfare does not currently publish a public developer API or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moonfare.png
layout: provider
modified: '2026-07-20'
name: Moonfare
nav: Providers
network: true
overview: 'Moonfare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Venture Capital, Fintech, and Investing.


  Moonfare''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moonfare/moonfare-2026-08-07T184242.png
security:
- kind: domain-security
  name: Moonfare Domain Security
  slug: moonfare-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Moonfare Vulnerability Disclosure
  slug: moonfare-vulnerability-disclosure
  summary_line: contact published
slug: moonfare
tags:
- Company
- Private Equity
- Venture Capital
- Fintech
- Investing
- Wealth Management
- Alternative Investments
- Financial Services
website: https://www.moonfare.com/
---
