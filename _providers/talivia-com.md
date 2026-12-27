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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Talivia provides revenue attribution analytics API documented at https://talivia.com/docs
  name: Talivia API
  slug: talivia-api
- description: Talivia API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Talivia API
  slug: talivia-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/talivia-com/rules/talivia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/talivia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/talivia-com/vocabulary/talivia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talivia-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/talivia-com/conformance/talivia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talivia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/talivia-com/llms/talivia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talivia-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/talivia-com/well-known/talivia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talivia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/talivia-com/hosts/talivia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talivia-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://talivia.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talivia.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://talivia.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://talivia.com/docs
- group: company
  title: ''
  type: Blog
  url: https://talivia.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://talivia.com/docs/installation-guides/nuxt
- group: auth
  href: https://artifacts.apis.io/talivia-com/security/talivia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talivia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talivia.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://talivia.com/mcp
  - status: 200
    url: https://talivia.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Talivia provides revenue attribution analytics for SaaS founders, connecting website sessions and payment data to reveal which traffic sources, campaigns, pages, and visitor journeys generate revenue. The platform helps founders understand customer acquisition ROI, optimize marketing spend, and grow sustainably through detailed analytics and actionable insights.
image: https://talivia.com/images/talivia-social-preview-20260730.png?v=20260730-2
layout: provider
modified: '2026-11-26'
name: Talivia
nav: Providers
network: true
overview: 'Talivia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Software-as-a-Service, Revenue, Attribution, and Marketing.


  The Talivia catalog on APIs.io includes 1 Spectral governance ruleset.


  Talivia''s developer surface includes documentation, engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Talivia API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: talivia-com-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 22.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talivia Domain Security
  slug: talivia-com-domain-security
  summary_line: TLSv1.3
slug: talivia-com
tags:
- Analytics
- Software-as-a-Service
- Revenue
- Attribution
- Marketing
website: https://talivia.com/
---
