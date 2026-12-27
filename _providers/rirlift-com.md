---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RIRLift Agentic Access
  operation_count: 8
  slug: rirlift-com-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.rirlift.com/actions
  baseurl_source: declared
  description: The Exercises API from RIRLift — 2 operation(s) for exercises.
  name: RIRLift Exercises API
  slug: rirlift-com-exercises-api
- baseURL: https://mcp.rirlift.com/actions
  baseurl_source: declared
  description: The Program Drafts API from RIRLift — 1 operation(s) for program drafts.
  name: RIRLift Program Drafts API
  slug: rirlift-com-program-drafts-api
- baseURL: https://mcp.rirlift.com/actions
  baseurl_source: declared
  description: The Program Format API from RIRLift — 1 operation(s) for program format.
  name: RIRLift Program Format API
  slug: rirlift-com-program-format-api
- baseURL: https://mcp.rirlift.com/actions
  baseurl_source: declared
  description: The Rir Accuracy API from RIRLift — 1 operation(s) for rir accuracy.
  name: RIRLift Rir Accuracy API
  slug: rirlift-com-rir-accuracy-api
- baseURL: https://mcp.rirlift.com/actions
  baseurl_source: declared
  description: The Training API from RIRLift — 1 operation(s) for training.
  name: RIRLift Training API
  slug: rirlift-com-training-api
- baseURL: https://mcp.rirlift.com/actions
  baseurl_source: declared
  description: The Volume Recovery API from RIRLift — 1 operation(s) for volume recovery.
  name: RIRLift Volume Recovery API
  slug: rirlift-com-volume-recovery-api
- baseURL: https://mcp.rirlift.com/actions
  baseurl_source: declared
  description: The Workouts API from RIRLift — 1 operation(s) for workouts.
  name: RIRLift Workouts API
  slug: rirlift-com-workouts-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/rirlift-com/capabilities/rirlift-com-capability-edges.yml
  title: RIRLift Business Capability Map
  type: CapabilityMap
  url: capabilities/rirlift-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rirlift-com/agentic-access/rirlift-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rirlift-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rirlift-com/rules/rirlift-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rirlift-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/rirlift-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rirlift-com/authentication/rirlift-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rirlift-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/rirlift-com/errors/rirlift-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rirlift-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rirlift-com/conformance/rirlift-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rirlift-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rirlift-com/llms/rirlift-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rirlift-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rirlift-com/well-known/rirlift-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rirlift-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rirlift-com/hosts/rirlift-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rirlift-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rirlift-com/vendors/rirlift-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rirlift-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.rirlift.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rirlift.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rirlift.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.rirlift.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rirlift.com/guides/connect-your-ai/chatgpt/
- group: docs
  title: ''
  type: APIReference
  url: https://www.rirlift.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/rirlift-com/scopes/rirlift-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rirlift-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/rirlift-com/security/rirlift-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rirlift-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rirlift.com/
created: '2026-11-23'
description: RIRLift is a free workout tracking app that uses AI to suggest your next lift weights based on logged training data. It offers unlimited workouts, automatic import from other trackers, and a conversational Coach that provides projections, recovery insights, and personalized programming without requiring an account.
image: https://www.rirlift.com/assets/og-home.png
layout: provider
modified: '2026-11-23'
name: RIRLift
nav: Providers
network: true
overview: 'RIRLift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Exercises API, Program Drafts API, Program Format API, and 4 more. Tagged areas include Workout Tracker and Weightlifting.


  The RIRLift catalog on APIs.io includes 1 Spectral governance ruleset.


  RIRLift''s developer surface includes authentication, support, documentation, engineering blog, getting-started guide, API reference, and 14 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: RIRLift API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: rirlift-com-rules
scopes:
- name: RIRLift Scopes
  scope_count: 2
  slug: rirlift-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.37
  coverage:
    artifact_dirs: 20
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RIRLift Authentication
  slug: rirlift-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RIRLift Domain Security
  slug: rirlift-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: rirlift-com-main
  slug: rirlift-com-main
  url: https://artifacts.apis.io/rirlift-com/skills/rirlift-com-main.md
slug: rirlift-com
tags:
- Workout Tracker
- Weightlifting
website: https://rirlift.com/
---
