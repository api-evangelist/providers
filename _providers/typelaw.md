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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/typelaw/plans/typelaw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typelaw-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.typelaw.com/
- group: company
  title: ''
  type: Blog
  url: https://www.typelaw.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.typelaw.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.typelaw.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.typelaw.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://app.typelaw.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.typelaw.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typelaw.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typelaw.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/typelaw
- group: agent
  href: https://artifacts.apis.io/typelaw/llms/typelaw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typelaw-llms.txt
- group: auth
  href: https://artifacts.apis.io/typelaw/security/typelaw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typelaw-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/typelaw/terms/typelaw-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/typelaw-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/typelaw/privacy/typelaw-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/typelaw-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/typelaw/eligibility/typelaw-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/typelaw-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/typelaw/data-license/typelaw-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/typelaw-data-license.yml
created: '2026-07-17'
description: TypeLaw is an AI-powered legal document automation platform that formats and prepares court-compliant briefs for attorneys, paralegals, and law firms. Lawyers upload a draft brief and pick the court, and TypeLaw automatically produces a compliant PDF with tables of contents, tables of authorities, hyperlinked citations, cover pages, and certificates, with a human expert reviewing every document before delivery. A Bloomberg Beta portfolio company, TypeLaw delivers its product through its web application and does not currently publish a public developer API.
image: https://www.typelaw.com/wp-content/uploads/2023/07/typelaw.jpg
layout: provider
modified: '2026-07-21'
name: TypeLaw
nav: Providers
network: true
overview: 'TypeLaw is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Document Automation, and Court Filings.


  TypeLaw''s developer surface includes engineering blog, pricing, support, signup flow, and 13 more developer resources.'
plans:
- name: TypeLaw Plans Pricing
  plan_count: 4
  slug: typelaw-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 21.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/typelaw/typelaw-2026-09-02T164656.png
security:
- kind: domain-security
  name: TypeLaw Domain Security
  slug: typelaw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: typelaw
tags:
- Company
- Legal
- Legal Tech
- Document Automation
- Court Filings
- Briefs
- Artificial Intelligence
website: https://www.typelaw.com/
---
