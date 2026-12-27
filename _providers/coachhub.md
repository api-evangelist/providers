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
  type: Blog
  url: https://www.coachhub.com/blogs
- group: company
  title: ''
  type: Website
  url: https://coachhub.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coachhub.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coachhub.com/terms
- group: auth
  title: ''
  type: Compliance
  url: https://www.coachhub.com/data-privacy
- group: auth
  title: ''
  type: Security
  url: https://www.coachhub.com/data-privacy
- group: auth
  href: https://artifacts.apis.io/coachhub/security/coachhub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coachhub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coachhub/security/coachhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coachhub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coachhub/security/coachhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coachhub-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/coachhub/privacy/coachhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coachhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coachhub/compliance/coachhub-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coachhub-compliance.yml
- group: other
  href: https://artifacts.apis.io/coachhub/eligibility/coachhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coachhub-eligibility.yml
created: '2026-07-17'
description: CoachHub is a global digital coaching platform (headquartered in Berlin) that lets enterprises deliver scalable, measurable one-to-one coaching to their entire workforce through web and mobile apps. Its network spans 3,500+ certified business coaches across 90+ countries with sessions in 80+ languages, matched to learners via AI, and it ships an AI coaching companion (AIMY). CoachHub serves 1,000+ enterprise clients and is backed by SoftBank Vision Fund 2, Sofina, HV Capital, Partech and Speedinvest. It offers an account-managed integration approach (SSO, automated provisioning and data sync) with HR/LMS systems such as Workday, SAP, Oracle, Ceridian and Microsoft Teams, but publishes no public developer API, OpenAPI, SDKs or GitHub repositories. The platform is ISO 27001, ISO 27701, SOC 2 Type II, TISAX and PCI DSS Level 1 certified and GDPR/CCPA compliant.
image: https://cdn.prod.website-files.com/67f39459718ec3640acc9e39/682b6cf720382b1a965e1734_icon-circle.svg
layout: provider
modified: '2026-10-06'
name: coachhub
nav: Providers
network: true
overview: 'coachhub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Digital Coaching, Learning and Development, and Human Resources.


  coachhub''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.15
      facet: regulatory
      mean: 18.8
      score: 26.5
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coachhub/coachhub-2026-07-25T205813.png
security:
- kind: domain-security
  name: coachhub Domain Security
  slug: coachhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: coachhub Vulnerability Disclosure
  slug: coachhub-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: coachhub Trust Center
  slug: coachhub-trust-center
  summary_line: ISO 27001, ISO 27701, SOC 2 Type II, TISAX, PCI DSS Level 1, ISO 9001, GDPR, CCPA
slug: coachhub
tags:
- Company
- Ai Enterprise Software
- Digital Coaching
- Learning and Development
- Human Resources
- Employee Development
- Software-as-a-Service
website: https://coachhub.io/
---
