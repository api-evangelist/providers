---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for health checks, submitting feedback, managing feedback data, ratings, ideas, churn events, and contact messages.
  name: SeggWat Service API
  slug: seggwat-service-api
- baseURL: https://seggwat.com/api/v1
  baseurl_source: declared
  description: API for health checks, submitting feedback, managing feedback data, ratings, ideas, churn events, and contact messages. Includes project-level summary and stats endpoints optimised for mobile dashboar
  name: SeggWat Service API API
  slug: seggwat-service-api-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/seggwat-com/plans/seggwat-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seggwat-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seggwat-com/rules/seggwat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seggwat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/seggwat-com/json-ld/seggwat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seggwat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/seggwat-com/vocabulary/seggwat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seggwat-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seggwat-com/data-model/seggwat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seggwat-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/seggwat-com/cli/seggwat-com-cli.yml
  title: ''
  type: CLI
  url: cli/seggwat-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/seggwat-com/changelog/seggwat-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seggwat-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/seggwat-com/conventions/seggwat-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/seggwat-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/seggwat-com/conventions/seggwat-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seggwat-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/seggwat-com/authentication/seggwat-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seggwat-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/seggwat-com/errors/seggwat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seggwat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seggwat-com/conformance/seggwat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seggwat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seggwat-com/llms/seggwat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seggwat-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/seggwat-com/well-known/seggwat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seggwat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/seggwat-com/hosts/seggwat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seggwat-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seggwat.com/legal/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://seggwat.com/p/30ee9905-d184-4473-acb2-159b3fe6c066/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seggwat.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://seggwat.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seggwat
- group: operate
  title: ''
  type: ChangeLog
  url: https://seggwat.com/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://seggwat.com/docs/api-reference/ideas
- group: start
  title: ''
  type: GettingStarted
  url: https://seggwat.com/docs/general/quickstart
- group: auth
  href: https://artifacts.apis.io/seggwat-com/security/seggwat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seggwat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seggwat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://seggwat.com/docs/general/index
- group: commercial
  title: ''
  type: Pricing
  url: https://seggwat.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://seggwat.com/blog
- group: company
  title: ''
  type: About
  url: https://seggwat.com/about
created: '2026-11-24'
description: SeggWat provides a feedback widget for indie hackers and small teams, enabling solo founders to gather user insights, ideas, and live chat in one place. The service offers fast understanding of users and helps ship the right features, with pricing starting at $6 per month. It aims to replace costly enterprise solutions with a lightweight, affordable tool for early-stage startups.
image: https://seggwat.com/static/og-image.jpg
json_schemas:
- name: AgentFeedbackInput
  property_count: 5
  slug: seggwat-com-agent-feedback-input
- name: ChangelogEntry
  property_count: 13
  slug: seggwat-com-changelog-entry
- name: ChurnEvent
  property_count: 11
  slug: seggwat-com-churn-event
- name: ContactMessage
  property_count: 11
  slug: seggwat-com-contact-message
- name: Idea
  property_count: 15
  slug: seggwat-com-idea
- name: Survey
  property_count: 13
  slug: seggwat-com-survey
jsonld:
- class_count: 100
  name: Seggwat Com Context
  property_count: 173
  slug: seggwat-com-context
layout: provider
modified: '2026-11-24'
name: SeggWat
nav: Providers
network: true
overview: 'SeggWat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Service API API, and 1 more. Tagged areas include Feedback, IndieHackers, Software-as-a-Service, Startups, and Widgets.


  The SeggWat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SeggWat''s developer surface includes CLI, changelog, authentication, API reference, getting-started guide, documentation, pricing, and 22 more developer resources.'
plans:
- name: SeggWat Plans Pricing
  plan_count: 2
  slug: seggwat-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SeggWat API Rules
  rule_count: 62
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 15
  slug: seggwat-com-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.93
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: SeggWat Authentication
  slug: seggwat-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SeggWat Domain Security
  slug: seggwat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seggwat-com
tags:
- Feedback
- IndieHackers
- Software-as-a-Service
- Startups
- Widgets
website: https://seggwat.com/
---
