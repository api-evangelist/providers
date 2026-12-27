---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  href: https://artifacts.apis.io/draftwise/plans/draftwise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/draftwise-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.draftwise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.draftwise.com/product
- group: company
  title: ''
  type: Blog
  url: https://www.draftwise.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.draftwise.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.draftwise.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.draftwise.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.draftwise.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.draftwise.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/draftwise
- group: auth
  href: https://artifacts.apis.io/draftwise/security/draftwise-trust-center.yml
  title: DraftWise Trust Center
  type: TrustCenter
  url: security/draftwise-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.draftwise.com/security
- group: design
  href: https://artifacts.apis.io/draftwise/conformance/draftwise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/draftwise-conformance.yml
- group: auth
  href: https://artifacts.apis.io/draftwise/security/draftwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/draftwise-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/draftwise/terms/draftwise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/draftwise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/draftwise/privacy/draftwise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/draftwise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/draftwise/compliance/draftwise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/draftwise-compliance.yml
- group: other
  href: https://artifacts.apis.io/draftwise/eligibility/draftwise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/draftwise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/draftwise/ai-preferences/draftwise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/draftwise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/draftwise/data-license/draftwise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/draftwise-data-license.yml
created: '2026-07-17'
description: DraftWise is an AI-powered contract drafting, review, and negotiation platform for legal teams that grounds generative drafting in a firm's own precedent, deal history, clauses, playbooks, and guidance. It works primarily as a Microsoft Word add-in and connects to document management systems including iManage and NetDocuments, plus market intelligence from EDGAR filings. Products include Deal Table contract intelligence, Playbook Studio, a Knowledge Console, and an enterprise Deal Context API that surfaces transactional deal history and precedent to agents and applications. DraftWise serves Big Law, mid-market firms, and in-house teams across ad tech, defense, investment funds, life sciences, real estate, and SaaS. The company is SOC 2 Type II and ISO 27001 certified, GDPR compliant, and holds UK Cyber Essentials Plus. Backed by Index Ventures.
image: https://cdn.prod.website-files.com/6882856daf9021fbbe98f174/6882beae3bbbd115a0c29b3a_dw_logo-nav.svg
layout: provider
modified: '2026-07-18'
name: DraftWise
nav: Providers
network: true
overview: 'DraftWise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Legal, Legal Tech, and Contract Management.


  DraftWise''s developer surface includes documentation, engineering blog, support, pricing, signup flow, and 15 more developer resources.'
plans:
- name: DraftWise Plans Pricing
  plan_count: 0
  slug: draftwise-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 25.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.75
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 25.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/draftwise/draftwise-2026-07-25T212340.png
security:
- kind: domain-security
  name: DraftWise Domain Security
  slug: draftwise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DraftWise Trust Center
  slug: draftwise-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR, Cyber Essentials Plus
slug: draftwise
tags:
- Company
- Business Applications
- Legal
- Legal Tech
- Contract Management
- Contract Drafting
- Artificial Intelligence
- Document Management
- Legal AI
website: https://www.draftwise.com/
---
