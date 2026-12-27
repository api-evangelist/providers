---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/talentium/plans/talentium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talentium-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://talentium.io/
- group: company
  title: ''
  type: About
  url: https://talentium.io/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://talentium.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://talentium.io/journal/
- group: start
  title: ''
  type: SignUp
  url: https://talentium.site/
- group: operate
  title: ''
  type: Support
  url: https://talentium.io/book-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talentium.io/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talentium.io/legal/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/talentiumio/
- group: auth
  title: ''
  type: Compliance
  url: https://talentium.io/security/
- group: design
  href: https://artifacts.apis.io/talentium/conformance/talentium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talentium-conformance.yml
- group: auth
  href: https://artifacts.apis.io/talentium/security/talentium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talentium-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/talentium/llms/talentium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talentium-llms.txt
- group: commercial
  href: https://artifacts.apis.io/talentium/terms/talentium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/talentium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/talentium/privacy/talentium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/talentium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/talentium/compliance/talentium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/talentium-compliance.yml
- group: other
  href: https://artifacts.apis.io/talentium/eligibility/talentium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/talentium-eligibility.yml
created: '2026-07-17'
description: Talentium is an end-to-end, AI-powered hiring platform that automates candidate sourcing, screening, and outreach so founders, in-house talent teams, and recruitment agencies can fill roles faster. It combines deep talent search across public sources (including technical talent on GitHub), your own network, and applicant pools with AI ranking, a unified candidate-communication inbox, interview assistance, branded career pages with job-board distribution, and ATS pipeline tracking — plus an autonomous hiring assistant ("Ted") and 60+ integrations. The platform is GDPR-compliant, hosted in EU data centers with end-to-end encryption, and is available on the Google Cloud Marketplace. Backed by EQT Ventures. This profile was enriched from the company's public web surface; Talentium publishes no public developer/API surface as of this pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/talentium.png
layout: provider
modified: '2026-07-21'
name: Talentium
nav: Providers
network: true
overview: 'Talentium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, Hiring, and Human Resources.


  Talentium''s developer surface includes pricing, engineering blog, signup flow, support, and 14 more developer resources.'
plans:
- name: Talentium Plans Pricing
  plan_count: 4
  slug: talentium-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 18.8
      score: 18.6
      weight: 0.15
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 25.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/talentium/talentium-2026-09-02T162444.png
security:
- kind: domain-security
  name: Talentium Domain Security
  slug: talentium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talentium
tags:
- Company
- Artificial Intelligence
- Recruiting
- Hiring
- Human Resources
- Talent Acquisition
- Candidate Sourcing
- Applicant Tracking
website: https://talentium.io/
---
