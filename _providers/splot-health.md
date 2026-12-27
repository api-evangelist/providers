---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Splot Agentic Access
  operation_count: 1
  slug: splot-health-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read and write your Splot food journal with a personal API key.
  name: Splot API
  slug: splot-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/splot-health/agentic-access/splot-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/splot-health-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/splot-health/rules/splot-health-rules.yml
  title: ''
  type: Spectral
  url: rules/splot-health-rules.yml
- group: design
  href: https://artifacts.apis.io/splot-health/vocabulary/splot-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/splot-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/splot-health/conventions/splot-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splot-health-conventions.yml
- group: auth
  href: https://artifacts.apis.io/splot-health/authentication/splot-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splot-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/splot-health/conformance/splot-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splot-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/splot-health/llms/splot-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splot-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/splot-health/well-known/splot-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/splot-health-security.txt
- group: agent
  href: https://artifacts.apis.io/splot-health/well-known/splot-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splot-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/splot-health/hosts/splot-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/splot-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/splot-health/vendors/splot-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/splot-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://splot.health/terms
- group: operate
  title: ''
  type: Support
  url: https://splot.health/support
- group: auth
  title: ''
  type: Security
  url: https://splot.health/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://splot.health/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://splot.health/docs
- group: company
  title: ''
  type: Blog
  url: https://splot.health/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://splot.health/docs/app/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://splot.health/docs/api/quickstart
- group: auth
  href: https://artifacts.apis.io/splot-health/security/splot-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/splot-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/splot-health/security/splot-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splot-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://splot.health/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://splot.health/openapi.json
  - status: 401
    url: https://app.splot.health/mcp
  - status: 200
    url: https://splot.health/
  reason: partner-login
  state: gated
created: '2026-11-25'
description: 'splot-health is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://splot.health/social/landing.png
layout: provider
modified: '2026-11-25'
name: Splot
nav: Providers
network: true
overview: 'Splot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Fitness, Nutrition, Tracking, and Wellness.


  The Splot catalog on APIs.io includes 1 Spectral governance ruleset.


  Splot''s developer surface includes authentication, support, documentation, engineering blog, getting-started guide, API reference, and 16 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Splot API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: splot-health-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    base: 24.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Splot Authentication
  slug: splot-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Splot Domain Security
  slug: splot-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Splot Vulnerability Disclosure
  slug: splot-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: splot-health
tags:
- Health
- Fitness
- Nutrition
- Tracking
- Wellness
website: https://splot.health/
---
