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
  url: https://earnin.com
- group: company
  title: ''
  type: Blog
  url: https://earnin.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.earnin.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app2.earnin.com/questionnaire
- group: commercial
  title: ''
  type: TermsOfService
  url: https://earnin.com/privacyandterms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://earnin.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.earnin.com
- group: auth
  title: ''
  type: Security
  url: https://earnin.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/earnin/security/earnin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/earnin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/earnin/security/earnin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earnin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/earnin/well-known/earnin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earnin-well-known.yml
- group: auth
  href: https://artifacts.apis.io/earnin/well-known/earnin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/earnin-security.txt
- group: other
  href: https://artifacts.apis.io/earnin/compliance/earnin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/earnin-compliance.yml
created: '2026-07-17'
description: Earnin (formerly Activehours) is a consumer financial technology company offering earned wage access (EWA) that lets workers tap the pay they have already earned before their scheduled payday. Its mobile app products include Cash Out (access earned wages up to $150/day and $1,000/pay period with no mandatory fees), Live Pay and the EarnIn Card, Early Pay, Balance Shield overdraft protection, credit monitoring, FDIC-insured Savings Jars, and an EarnIn Payroll offering for businesses. Earnin is a consumer app rather than an API platform; it publishes no public developer portal or API, but does operate a vulnerability-disclosure program (security.txt via Inspectiv) and a trust center. It was surfaced as a portfolio company of a16z, Felicis, Matrix Partners, Ribbit Capital, and Trinity Ventures and profiled in the API Evangelist network.
image: https://www.earnin.com/assets/img/share.png
layout: provider
modified: '2026-07-18'
name: Earnin
nav: Providers
network: true
overview: 'Earnin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Earned Wage Access, Consumer Finance, and Payments.


  Earnin''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 20.4
      score: 22.4
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earnin/earnin-2026-07-25T212655.png
security:
- kind: domain-security
  name: Earnin Domain Security
  slug: earnin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Earnin Vulnerability Disclosure
  slug: earnin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: earnin
tags:
- Company
- Fintech
- Earned Wage Access
- Consumer Finance
- Payments
- Banking
- Mobile App
- Payroll
website: https://earnin.com
---
