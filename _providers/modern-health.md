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
- group: auth
  href: https://artifacts.apis.io/modern-health/security/modern-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/modern-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/modern-health/security/modern-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/modern-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/modern-health/security/modern-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modern-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.modernhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.modernhealth.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinmodernhealth.com/
- group: auth
  title: ''
  type: Security
  url: https://www.modernhealth.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modernhealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modernhealth.com/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://www.modernhealth.com/security
- group: start
  title: ''
  type: Login
  url: https://my.joinmodernhealth.com/
- group: design
  href: https://artifacts.apis.io/modern-health/lifecycle/modern-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modern-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/modern-health/llms/modern-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modern-health-llms.txt
created: '2026-07-17'
description: Modern Health is a global mental health benefits platform that employers offer to their workforce, positioning itself as "the global standard in mental health" with evidence-based, equitable care delivered worldwide. Its Adaptive Care Model spans self-guided digital tools, 1:1 coaching, therapy and counseling, group support Circles, and crisis care, matched to members through a Stepped Care methodology. The platform serves employers, benefits consultants, health plans, and providers, delivering care in 80+ languages across a proprietary provider network spanning 200+ countries and territories. Modern Health does not publish a public developer API; its surfaces are member and admin web/mobile applications, a status page, and a security/trust program. This profile was surfaced as a portfolio company of Battery Ventures and enriched with the company's real operational, security, and legal surface.
image: https://www.modernhealth.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Modern Health
nav: Providers
network: true
overview: 'Modern Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Healthcare, Employee Benefits, and Wellness.


  Modern Health''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 17.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modern-health/modern-health-2026-08-07T184004.png
security:
- kind: domain-security
  name: Modern Health Domain Security
  slug: modern-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Modern Health Vulnerability Disclosure
  slug: modern-health-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Modern Health Trust Center
  slug: modern-health-trust-center
  summary_line: HIPAA, GDPR
slug: modern-health
tags:
- Company
- Mental Health
- Healthcare
- Employee Benefits
- Wellness
- Digital Health
- Human Resources
website: https://www.modernhealth.com/
---
