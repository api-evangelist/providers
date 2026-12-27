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
- group: auth
  title: ''
  type: Compliance
  url: https://www.webpt.com/admin-security
- group: auth
  href: https://artifacts.apis.io/webpt/security/webpt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/webpt-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/webpt/security/webpt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webpt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.webpt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.webpt.com/integrations
- group: build
  title: ''
  type: Integrations
  url: https://www.webpt.com/integrations
- group: company
  title: ''
  type: Partners
  url: https://www.webpt.com/partners
- group: commercial
  title: ''
  type: Pricing
  url: https://www.webpt.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.webpt.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webpt.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webpt.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.webpt.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.webpt.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webpt
- group: commercial
  href: https://artifacts.apis.io/webpt/terms/webpt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webpt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webpt/privacy/webpt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webpt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webpt/compliance/webpt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/webpt-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/webpt/data-license/webpt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webpt-data-license.yml
created: '2026-07-17'
description: WebPT is a rehabilitation-therapy software company providing a cloud practice-management platform for physical, occupational, and speech therapy and behavioral-health clinics. Its integrated suite spans clinical documentation and EMR, billing and revenue-cycle management, front-office scheduling and digital patient intake, benefits verification, home exercise programs, patient engagement and outcomes tracking, marketing, and practice analytics. WebPT connects to 60+ EHR and healthcare systems (Epic, athenahealth, Veradigm, McKesson, Meditech, Oracle Cloud, ModMed and others) through an integrations program built on HL7 interfaces (ADT, BAR, DFT, MDM/ORU). WebPT does not publish a public REST API, developer portal, or OpenAPI definition; integration is arranged through its partner and integrations program. WebPT is a Battery Ventures portfolio company.
image: https://www.webpt.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: WebPT
nav: Providers
network: true
overview: 'WebPT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Physical Therapy, Rehabilitation, and Electronic Health Records.


  WebPT''s developer surface includes documentation, pricing, engineering blog, signup flow, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 12.1
      score: 13.3
      weight: 0.15
    base: 21.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webpt/webpt-2026-09-02T170533.png
security:
- kind: domain-security
  name: WebPT Domain Security
  slug: webpt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: WebPT Trust Center
  slug: webpt-trust-center
  summary_line: SOC 2, HIPAA
slug: webpt
tags:
- Company
- Healthcare
- Physical Therapy
- Rehabilitation
- Electronic Health Records
- Practice Management
- Medical Billing
- Patient Engagement
- HL7
- Health IT
website: https://www.webpt.com/
---
