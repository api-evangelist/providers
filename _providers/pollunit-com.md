---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Pollunit Agentic Access
  operation_count: 40
  slug: pollunit-com-agentic-access
  summary_line: 40 operations · 24 acting
api_count: 1
apis:
- baseURL: https://pollunit.com
  baseurl_source: declared
  description: The Options API from Pollunit — 2 operation(s) for options.
  name: Pollunit Options API
  slug: pollunit-com-options-api
- baseURL: https://pollunit.com
  baseurl_source: declared
  description: The Polls API from Pollunit — 2 operation(s) for polls.
  name: Pollunit Polls API
  slug: pollunit-com-polls-api
- baseURL: https://pollunit.com
  baseurl_source: declared
  description: The Voters API from Pollunit — 2 operation(s) for voters.
  name: Pollunit Voters API
  slug: pollunit-com-voters-api
- baseURL: https://pollunit.com
  baseurl_source: declared
  description: The Votes API from Pollunit — 2 operation(s) for votes.
  name: Pollunit Votes API
  slug: pollunit-com-votes-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/pollunit-com/agentic-access/pollunit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pollunit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pollunit-com/plans/pollunit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pollunit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pollunit-com/rules/pollunit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pollunit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pollunit-com/json-ld/pollunit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pollunit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pollunit-com/vocabulary/pollunit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pollunit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pollunit-com/data-model/pollunit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pollunit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pollunit-com/errors/pollunit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pollunit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pollunit-com/conformance/pollunit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pollunit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pollunit-com/llms/pollunit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pollunit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pollunit-com/a2a/pollunit-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pollunit-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pollunit-com/well-known/pollunit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pollunit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pollunit-com/hosts/pollunit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pollunit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pollunit-com/vendors/pollunit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pollunit-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://pollunit.com/en/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PollUnit
- group: auth
  href: https://artifacts.apis.io/pollunit-com/authentication/pollunit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pollunit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pollunit-com/security/pollunit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pollunit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pollunit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.pollunit.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://api.pollunit.com
- group: start
  title: ''
  type: GettingStarted
  url: https://pollunit.com/en
- group: operate
  title: ''
  type: Support
  url: https://pollunit.com/en/support
- group: company
  title: ''
  type: Blog
  url: https://pollunit.com/en/posts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pollunit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pollunit.com/privacy
created: '2026-11-21'
description: Pollunit provides an online poll maker platform that enables users to create, distribute, and analyze polls, surveys, contests, and voting events. The service offers features such as AI‑assisted poll creation, customizable templates, real‑time results, and integrations for gathering feedback, ideas, and decisions across various use‑cases. It supports free polls without registration and offers paid plans for advanced functionality and branding.
image: https://pollunit.com/assets/brand/pollunit_meta-54ee6f62cd1c48537796989b5972b38d0195f0b044a308e4127ae997fefe44b7.jpg
json_schemas:
- name: OptionListItem
  property_count: 28
  slug: pollunit-com-option-list-item
- name: Option
  property_count: 46
  slug: pollunit-com-option
- name: Poll
  property_count: 18
  slug: pollunit-com-poll
- name: Vote
  property_count: 12
  slug: pollunit-com-vote
- name: Voter
  property_count: 11
  slug: pollunit-com-voter
- name: VoterUpdateRequest
  property_count: 1
  slug: pollunit-com-voter-update-request
jsonld:
- class_count: 24
  name: Pollunit Com Context
  property_count: 202
  slug: pollunit-com-context
layout: provider
modified: '2026-11-21'
name: Pollunit
nav: Providers
network: true
overview: 'Pollunit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Options API, Polls API, Voters API, and 1 more. Tagged areas include Polling, Surveys, Online Voting, Software-as-a-Service, and Community.


  The Pollunit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pollunit''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
plans:
- name: Pollunit Plans Pricing
  plan_count: 8
  slug: pollunit-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Pollunit API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 5
  slug: pollunit-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pollunit Authentication
  slug: pollunit-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pollunit Domain Security
  slug: pollunit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pollunit-com
tags:
- Polling
- Surveys
- Online Voting
- Software-as-a-Service
- Community
website: https://pollunit.com/
---
