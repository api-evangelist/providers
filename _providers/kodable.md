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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.kodable.com/
- group: start
  title: ''
  type: Login
  url: https://game.kodable.com
- group: start
  title: ''
  type: SignUp
  url: https://www.kodable.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kodable.com/plans
- group: operate
  title: ''
  type: Support
  url: https://support.kodable.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kodable.com/learn
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kodable.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resources.kodable.com/KodableTOS.pdf
- group: auth
  title: ''
  type: Compliance
  url: https://www.kodable.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.kodable.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.kodable.com/careers
- group: design
  href: https://artifacts.apis.io/kodable/conformance/kodable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kodable-conformance.yml
- group: auth
  href: https://artifacts.apis.io/kodable/security/kodable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodable-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kodable/llms/kodable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodable-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kodable/terms/kodable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kodable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kodable/privacy/kodable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kodable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kodable/eligibility/kodable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kodable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kodable/ai-preferences/kodable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kodable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kodable/data-license/kodable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kodable-data-license.yml
created: '2026-07-17'
description: Kodable is a San Diego, California based educational technology company that makes self-guided coding, computer science, and digital literacy games for elementary school students in grades K-5. Its product line includes Kodable Basics (an introduction to programming concepts for pre-readers), Kodable Creator (game design and coding with AI-assisted tutoring), Kodable Typing (keyboarding practice), and Bug World (JavaScript and object-oriented programming). Kodable sells to elementary schools and districts as well as directly to parents, pairing the student games with a teacher dashboard, K-5 curriculum, lesson plans, and professional development. The company is a Student Privacy Pledge signatory and a member of the Student Data Privacy Consortium, and publishes a privacy center covering COPPA, its EULA, terms of service, and district Data Privacy Agreement review. Kodable was surfaced as a 500 Global portfolio company. As of this enrichment pass Kodable publishes no public API,
  developer portal, SDKs, or machine-readable API artifacts - it is a consumer and school facing application rather than an API provider.
image: https://cdn.prod.website-files.com/62f10984b7ece0cd68b339a1/65d39fd76cabe2c1a0fcfee7_kodable.jpg
layout: provider
modified: '2026-07-19'
name: Kodable
nav: Providers
network: true
overview: 'Kodable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Learning.


  Kodable''s developer surface includes signup flow, pricing, support, engineering blog, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 18.4
      score: 18.9
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.68
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: coppa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodable/kodable-2026-07-25T224040.png
security:
- kind: domain-security
  name: Kodable Domain Security
  slug: kodable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kodable
tags:
- Company
- Education
- EdTech
- K-12
- Learning
- Coding Education
- Computer Science
- Games
- Children
website: https://www.kodable.com/
---
