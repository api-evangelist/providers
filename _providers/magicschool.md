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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/magicschool/plans/magicschool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magicschool-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.magicschool.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.magicschool.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.magicschool.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.magicschool.ai/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.magicschool.ai/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.magicschool.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magicschool.ai/privacy-security/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magicschool.ai/privacy-security/privacy-policy
- group: auth
  href: https://artifacts.apis.io/magicschool/security/magicschool-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magicschool-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.magicschool.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.magicschool.ai/privacy-security/vulnerability-disclosure-policy
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.magicschool.ai/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/magicschool/well-known/magicschool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magicschool-well-known.yml
- group: auth
  href: https://artifacts.apis.io/magicschool/security/magicschool-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magicschool-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magicschool/security/magicschool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicschool-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/magicschool/terms/magicschool-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/magicschool-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/magicschool/privacy/magicschool-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/magicschool-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/magicschool/compliance/magicschool-compliance.yml
  title: ''
  type: Attestations
  url: compliance/magicschool-compliance.yml
- group: other
  href: https://artifacts.apis.io/magicschool/eligibility/magicschool-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/magicschool-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/magicschool/ai-preferences/magicschool-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/magicschool-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/magicschool/data-license/magicschool-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/magicschool-data-license.yml
created: '2026-07-17'
description: MagicSchool is an AI platform for K-12 education, used by schools and districts to save teachers time and personalize learning. It offers 80+ AI-powered teacher tools (lesson and unit planning, rubrics, IEP support, differentiation, assessment writing, communication) and 50+ student tools delivered through a moderated, student-safe AI assistant, alongside district-level administration with enterprise controls, data dashboards, and single sign-on. The platform emphasizes responsible AI and privacy for education, and integrates with the major classroom ecosystems (Google, Clever, Canvas, ClassLink, Schoology, Microsoft). MagicSchool is a Bain Capital Ventures portfolio company. No public developer API is offered at this time; this profile captures the company's public web, trust, and security surface.
image: https://www.magicschool.ai/favicon.ico
layout: provider
modified: '2026-07-20'
name: MagicSchool
nav: Providers
network: true
overview: 'MagicSchool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Education, EdTech, and Artificial Intelligence.


  MagicSchool''s developer surface includes engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: MagicSchool Plans Pricing
  plan_count: 4
  slug: magicschool-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 18.4
      score: 26.7
      weight: 0.15
    base: 26.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 21.4
  previous_composite: 27.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magicschool/magicschool-2026-07-25T225855.png
security:
- kind: domain-security
  name: MagicSchool Domain Security
  slug: magicschool-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MagicSchool Vulnerability Disclosure
  slug: magicschool-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: MagicSchool Trust Center
  slug: magicschool-trust-center
  summary_line: SOC 2, GDPR
slug: magicschool
tags:
- Company
- Ai Apps
- Education
- EdTech
- Artificial Intelligence
- K-12
- Teachers
- Learning
website: https://www.magicschool.ai/
---
