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
  url: https://www.3plearning.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.3plearning.com/free-trial/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.3plearning.com/quote/
- group: operate
  title: ''
  type: Support
  url: https://support.3plearning.com/
- group: company
  title: ''
  type: Blog
  url: https://www.3plearning.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.3plearning.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.3plearning.com/privacy/
- group: auth
  href: https://artifacts.apis.io/3p-learning-pty/security/3p-learning-pty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3p-learning-pty-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/3p-learning-pty/llms/3p-learning-pty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3p-learning-pty-llms.txt
- group: commercial
  href: https://artifacts.apis.io/3p-learning-pty/terms/3p-learning-pty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3p-learning-pty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3p-learning-pty/privacy/3p-learning-pty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3p-learning-pty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3p-learning-pty/eligibility/3p-learning-pty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3p-learning-pty-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/3p-learning-pty/data-license/3p-learning-pty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/3p-learning-pty-data-license.yml
created: '2026-07-17'
description: 3P Learning is an educational technology company that builds blended learning software for mathematics and literacy used by schools and families worldwide. Its product family includes Mathletics, Mathseeds, Reading Eggs, Writing Legends, LiteracyPlanet and Brightpath, reaching more than 20 million students across 130+ countries. The programs pair interactive student activities with teacher dashboards, reporting and curriculum-aligned content, and integrate into school systems via single sign-on and rostering standards such as Clever and LTI. 3P Learning is backed by Insight Partners and profiled in the API Evangelist network. This company publishes consumer and school-facing web and mobile products but does not expose a public first-party developer API or documented API surface.
image: https://www.3plearning.com/apple-icon-180x180.png
layout: provider
modified: '2026-07-17'
name: 3P Learning Pty
nav: Providers
network: true
overview: '3P Learning Pty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Mathematics, and Literacy.


  3P Learning Pty''s developer surface includes signup flow, pricing, support, engineering blog, and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.87
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3p-learning-pty/3p-learning-pty-2026-07-25T181151.png
security:
- kind: domain-security
  name: 3P Learning Pty Domain Security
  slug: 3p-learning-pty-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 3p-learning-pty
tags:
- Company
- Education
- EdTech
- Mathematics
- Literacy
- Learning
- Schools
- Software-as-a-Service
website: https://www.3plearning.com/
---
