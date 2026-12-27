---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RiskRecon REST API for programmatic access to security ratings, portfolio and toe (target-of-evaluation) analyses, findings, and evidence. Authenticated with a JWT bearer token. Multiple version prefi
  name: RiskRecon API
  slug: riskrecon-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.riskrecon.com/rss.xml
- group: other
  title: Mastercard
  type: ParentCompany
  url: https://apis.io/providers/mastercard/
- group: auth
  href: https://artifacts.apis.io/riskrecon/security/riskrecon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskrecon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.riskrecon.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.riskrecon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.riskrecon.com/v1/swagger/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.riskrecon.com/v1/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.riskrecon.com/academy
- group: operate
  title: ''
  type: Support
  url: https://www.riskrecon.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://blog.riskrecon.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.riskrecon.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riskrecon.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://portal.riskrecon.com/
- group: auth
  href: https://artifacts.apis.io/riskrecon/authentication/riskrecon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riskrecon-authentication.yml
- group: design
  href: https://artifacts.apis.io/riskrecon/errors/riskrecon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riskrecon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riskrecon/conventions/riskrecon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/riskrecon-conventions.yml
- group: design
  href: https://artifacts.apis.io/riskrecon/lifecycle/riskrecon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/riskrecon-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/riskrecon/llms/riskrecon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskrecon-llms.txt
- group: agent
  href: https://artifacts.apis.io/riskrecon/well-known/riskrecon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riskrecon-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/riskrecon/terms/riskrecon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/riskrecon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/riskrecon/eligibility/riskrecon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/riskrecon-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/riskrecon/data-license/riskrecon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/riskrecon-data-license.yml
created: '2026-07-17'
description: RiskRecon by Mastercard is a third-party and supply-chain cyber risk management platform that continuously assesses, rates, and monitors the cybersecurity posture of an organization and its vendor ecosystem. It produces objective, automated security ratings across dozens of security criteria, prioritizes findings by asset value and issue severity, and lets teams tune assessments to their own risk appetite. RiskRecon exposes a REST API (api.riskrecon.com) so customers can programmatically pull portfolio ratings, toe (target-of-evaluation) analyses, findings, and evidence into their own GRC, TPRM, and security workflows. Originally venture backed by Accel and others, RiskRecon was acquired by Mastercard and now operates as RiskRecon by Mastercard.
image: https://www.riskrecon.com/hubfs/riskrecon-by-mastercard-logo.png
layout: provider
modified: '2026-10-06'
name: RiskRecon
nav: Providers
network: true
overview: 'RiskRecon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security Ratings, Third-Party Risk Management, and Supply Chain Risk.


  RiskRecon''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 16 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 21.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/riskrecon/riskrecon-2026-09-02T154017.png
security:
- kind: authentication
  name: RiskRecon Authentication
  slug: riskrecon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RiskRecon Domain Security
  slug: riskrecon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: riskrecon
tags:
- Company
- Cybersecurity
- Security Ratings
- Third-Party Risk Management
- Supply Chain Risk
- Risk Management
- GRC
- Vendor Monitoring
- Attack Surface
website: https://www.riskrecon.com
---
