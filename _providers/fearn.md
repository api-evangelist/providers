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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/fearn/plans/fearn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fearn-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://fearn.ai/
- group: company
  title: ''
  type: About
  url: https://fearn.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://fearn.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://fearn.ai/resources
- group: operate
  title: ''
  type: Support
  url: https://fearn.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.fearn.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.fearn.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fearn.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fearn.ai/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://fearn.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fearn-ai
- group: other
  title: ''
  type: X
  url: https://x.com/fearn_ai
- group: design
  href: https://artifacts.apis.io/fearn/conformance/fearn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fearn-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fearn/security/fearn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fearn-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fearn/llms/fearn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fearn-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fearn/terms/fearn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fearn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fearn/privacy/fearn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fearn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fearn/compliance/fearn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fearn-compliance.yml
- group: other
  href: https://artifacts.apis.io/fearn/eligibility/fearn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fearn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fearn/ai-preferences/fearn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fearn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fearn/data-license/fearn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fearn-data-license.yml
created: '2026-07-17'
description: Fearn is the AI-native patent prosecution firm built for startups. It pairs former Big Law patent attorneys with proprietary, hallucination-resistant AI models built in-house by PhD computer scientists to take an invention from disclosure to a filing-ready provisional or non-provisional patent draft in minutes rather than the 50+ hours typical of traditional firms, at flat-rate pricing with automated labeled-figure generation and a money-back guarantee tied to claim allowance. Fearn self-hosts its entire AI infrastructure and uses no third-party model APIs, keeping invention disclosures confidential and compliant with SOC 2, ISO 27001, ISO 27701, and GDPR. Founded in 2025 and headquartered in San Francisco; backed by Kindred Ventures and a16z speedrun. Fearn is a legal-services company and does not currently publish a public developer API.
image: https://framerusercontent.com/images/ttif87tkoRO6GG5JMASkJkb5To.png
layout: provider
modified: '2026-07-19'
name: Fearn
nav: Providers
network: true
overview: 'Fearn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Patents, Intellectual Property, Legal Tech, and Patent Prosecution.


  Fearn''s developer surface includes pricing, engineering blog, support, signup flow, and 18 more developer resources.'
plans:
- name: Fearn Plans Pricing
  plan_count: 5
  slug: fearn-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 26.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.9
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fearn/fearn-2026-07-25T214310.png
security:
- kind: domain-security
  name: Fearn Domain Security
  slug: fearn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fearn
tags:
- Company
- Patents
- Intellectual Property
- Legal Tech
- Patent Prosecution
- Artificial Intelligence
- Legal Services
- Startups
website: https://fearn.ai/
---
