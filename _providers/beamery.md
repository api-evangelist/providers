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
  url: https://beamery.com/
- group: operate
  title: ''
  type: Support
  url: https://support.beamery.com/
- group: company
  title: ''
  type: Blog
  url: https://beamery.com/resources/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beamery.com/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beamery.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://beamery.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://beamery.com/compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.beamery.com/
- group: auth
  href: https://artifacts.apis.io/beamery/security/beamery-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beamery-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beamery/security/beamery-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beamery-trust-center.yml
- group: design
  href: https://artifacts.apis.io/beamery/conformance/beamery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beamery-conformance.yml
- group: auth
  href: https://artifacts.apis.io/beamery/security/beamery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beamery-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/beamery/llms/beamery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beamery-llms.txt
- group: commercial
  href: https://artifacts.apis.io/beamery/terms/beamery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beamery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beamery/privacy/beamery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beamery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beamery/compliance/beamery-compliance.yml
  title: ''
  type: Attestations
  url: compliance/beamery-compliance.yml
- group: other
  href: https://artifacts.apis.io/beamery/eligibility/beamery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beamery-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/beamery/data-license/beamery-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beamery-data-license.yml
created: '2026-07-17'
description: 'Beamery is an AI-powered talent lifecycle management and workforce transformation platform used by enterprises to unify fragmented talent data and run skills-based hiring. It combines a talent CRM (candidate relationship management), talent marketing, workforce and skills intelligence, internal talent mobility, and AI-driven candidate recommendations into a single system of record for talent. Beamery integrates with HR ecosystems such as Workday and SAP SuccessFactors and is delivered as enterprise SaaS. Backed by EQT Ventures and Index Ventures, it was added to the API Evangelist network and enriched with its public security, compliance, and trust surface. Sector: hr-tech.'
image: https://beamery.com/images/social.jpg
layout: provider
modified: '2026-07-18'
name: Beamery
nav: Providers
network: true
overview: 'Beamery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Talent, Recruiting, and Talent CRM.


  Beamery''s developer surface includes support, engineering blog, and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 18.8
      score: 30.0
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beamery/beamery-2026-07-25T202542.png
security:
- kind: domain-security
  name: Beamery Domain Security
  slug: beamery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Beamery Vulnerability Disclosure
  slug: beamery-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Beamery Trust Center
  slug: beamery-trust-center
  summary_line: ISO 27001, SOC 2 Type 2, CSA STAR Level 1, GDPR, CCPA
slug: beamery
tags:
- Company
- Human Resources
- Talent
- Recruiting
- Talent CRM
- Workforce Planning
- Skills Intelligence
- Artificial Intelligence
- Software-as-a-Service
website: https://beamery.com/
---
