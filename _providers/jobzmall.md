---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/jobzmall/plans/jobzmall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobzmall-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.jobzmall.com/
- group: agent
  href: https://artifacts.apis.io/jobzmall/llms/jobzmall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobzmall-llms.txt
- group: auth
  href: https://artifacts.apis.io/jobzmall/well-known/jobzmall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobzmall-security.txt
- group: agent
  href: https://artifacts.apis.io/jobzmall/well-known/jobzmall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobzmall-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobzmall/hosts/jobzmall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobzmall-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobzmall/vendors/jobzmall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobzmall-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.jobzmall.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.jobzmall.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jobzmall.com
- group: auth
  title: ''
  type: Security
  url: https://www.jobzmall.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.jobzmall.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jobzmall.com/employers/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.jobzmall.com/press
- group: company
  title: ''
  type: Blog
  url: https://blog.jobzmall.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.jobzmall.com/en/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.jobzmall.com/
- group: auth
  href: https://artifacts.apis.io/jobzmall/security/jobzmall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jobzmall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jobzmall/security/jobzmall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobzmall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobzmall/security/jobzmall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobzmall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jobzmall.com/
- group: commercial
  href: https://artifacts.apis.io/jobzmall/terms/jobzmall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jobzmall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jobzmall/privacy/jobzmall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jobzmall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jobzmall/compliance/jobzmall-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jobzmall-compliance.yml
- group: other
  href: https://artifacts.apis.io/jobzmall/eligibility/jobzmall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jobzmall-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jobzmall/ai-preferences/jobzmall-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jobzmall-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jobzmall/data-license/jobzmall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jobzmall-data-license.yml
created: '2026-10-26'
description: JobzMall is a video‑first talent marketplace that connects job seekers and employers through interactive video resumes and interviews. It aims to make the job‑finding process enjoyable, engaging and accessible for everyone, offering tools for creating video resumes, browsing opportunities, and hiring via video interviews.
layout: provider
modified: '2026-10-26'
name: JobzMall
nav: Providers
network: true
overview: 'JobzMall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Talent, Marketplace, and Hiring.


  JobzMall''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: JobzMall Plans Pricing
  plan_count: 4
  slug: jobzmall-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 31.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.58
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 33.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JobzMall Domain Security
  slug: jobzmall-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: JobzMall Vulnerability Disclosure
  slug: jobzmall-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: JobzMall Trust Center
  slug: jobzmall-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: jobzmall
tags:
- Company
- Video
- Talent
- Marketplace
- Hiring
- Resume
website: https://www.jobzmall.com/
---
