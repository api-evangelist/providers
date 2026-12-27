---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only course catalogue API for online CPR and first aid courses.
  name: Get Mandatory Training API
  slug: get-mandatory-training-api
- baseURL: https://getmandatorytraining.com
  baseurl_source: declared
  description: Lists the online courses offered for a country, with prices, what each course covers, and what we say about whether an employer will accept the certificate. Give people the employer_acceptance wording
  name: Get Mandatory Training course catalogue API API
  slug: get-mandatory-training-course-catalogue-api-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/getmandatorytraining-com/rules/getmandatorytraining-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getmandatorytraining-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getmandatorytraining-com/json-ld/getmandatorytraining-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getmandatorytraining-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getmandatorytraining-com/vocabulary/getmandatorytraining-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getmandatorytraining-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getmandatorytraining-com/conformance/getmandatorytraining-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getmandatorytraining-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/getmandatorytraining-com/plans/getmandatorytraining-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmandatorytraining-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getmandatorytraining-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getmandatorytraining-com/data-model/getmandatorytraining-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getmandatorytraining-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/getmandatorytraining-com/sandbox/getmandatorytraining-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getmandatorytraining-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/getmandatorytraining-com/errors/getmandatorytraining-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getmandatorytraining-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/getmandatorytraining-com/llms/getmandatorytraining-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmandatorytraining-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getmandatorytraining-com/a2a/getmandatorytraining-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getmandatorytraining-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getmandatorytraining-com/well-known/getmandatorytraining-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmandatorytraining-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmandatorytraining-com/hosts/getmandatorytraining-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmandatorytraining-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmandatorytraining.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://getmandatorytraining.com/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmandatorytraining.com/privacy
- group: start
  title: ''
  type: Login
  url: https://getmandatorytraining.com/login
- group: auth
  href: https://artifacts.apis.io/getmandatorytraining-com/security/getmandatorytraining-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmandatorytraining-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmandatorytraining.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getmandatorytraining.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://getmandatorytraining.com/agent/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://getmandatorytraining.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://getmandatorytraining.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://getmandatorytraining.com/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getmandatorytraining.com/.well-known/agent-skills/index.json
created: '2026-11-09'
description: Mandatory Training offers online CPR, AED and first aid courses for the United States, Canada, the United Kingdom and New Zealand. Courses are based on AHA/ECC and ILCOR guidelines, with free learning and paid certificates. The company is an independent Australian provider (AWFA Projects Pty Ltd) and does not provide medical services.
image: https://getmandatorytraining.com/static/hero.jpg
json_schemas:
- name: Acceptance
  property_count: 2
  slug: getmandatorytraining-com-acceptance
- name: CourseList
  property_count: 4
  slug: getmandatorytraining-com-course-list
- name: Course
  property_count: 17
  slug: getmandatorytraining-com-course
jsonld:
- class_count: 5
  name: Getmandatorytraining Com Context
  property_count: 25
  slug: getmandatorytraining-com-context
layout: provider
modified: '2026-11-09'
name: Mandatory Training
nav: Providers
network: true
overview: 'Mandatory Training publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Get Mandatory Training course catalogue API API, and 1 more. Tagged areas include Education, Health, Training, Online Courses, and Australia.


  The Mandatory Training catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mandatory Training''s developer surface includes sandbox, documentation, getting-started guide, pricing, and 21 more developer resources.'
plans:
- name: Mandatory Training Plans Pricing
  plan_count: 15
  slug: getmandatorytraining-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Mandatory Training API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: getmandatorytraining-com-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 47.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.78
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/getmandatorytraining-com/getmandatorytraining-com-2026-12-08T212122.png
security:
- kind: domain-security
  name: Mandatory Training Domain Security
  slug: getmandatorytraining-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: list-courses
  slug: getmandatorytraining-com-listCourses
  url: https://artifacts.apis.io/getmandatorytraining-com/skills/getmandatorytraining-com-listCourses.md
slug: getmandatorytraining-com
tags:
- Education
- Health
- Training
- Online Courses
- Australia
website: https://getmandatorytraining.com/
---
