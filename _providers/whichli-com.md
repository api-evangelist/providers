---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Whichli Agentic Access
  operation_count: 3
  slug: whichli-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://whichli.com
  baseurl_source: declared
  description: The Polls API from Whichli — 3 operation(s) for polls.
  name: Whichli Polls API
  slug: whichli-com-polls-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/whichli-com/agentic-access/whichli-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whichli-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/whichli-com/rules/whichli-com-rules.yml
  title: ''
  type: Spectral
  url: rules/whichli-com-rules.yml
- group: design
  href: https://artifacts.apis.io/whichli-com/json-ld/whichli-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whichli-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/whichli-com/vocabulary/whichli-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whichli-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/whichli-com/data-model/whichli-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whichli-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/whichli-com/errors/whichli-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/whichli-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/whichli-com/conformance/whichli-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whichli-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whichli-com/llms/whichli-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whichli-com-llms.txt
- group: other
  href: https://artifacts.apis.io/whichli-com/hosts/whichli-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whichli-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/whichli-com/vendors/whichli-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whichli-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whichli.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whichli.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://whichli.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://whichli.com/docs
- group: auth
  href: https://artifacts.apis.io/whichli-com/security/whichli-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whichli-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whichli.com/
created: '2026-11-28'
description: Whichli provides a free, no‑sign‑up web application that lets users create visual photo polls quickly. Users upload 2‑20 images, share a link, and collect votes in real‑time. The service offers multiple voting modes, automatic 30‑day privacy retention, and easy sharing to social platforms, making it ideal for quick decisions, feedback gathering, or fun contests.
image: https://whichli.com/opengraph-image
json_schemas:
- name: PollCreated
  property_count: 10
  slug: whichli-com-poll-created
- name: PollResults
  property_count: 8
  slug: whichli-com-poll-results
- name: Poll
  property_count: 8
  slug: whichli-com-poll
jsonld:
- class_count: 5
  name: Whichli Com Context
  property_count: 21
  slug: whichli-com-context
layout: provider
modified: '2026-11-28'
name: Whichli
nav: Providers
network: true
overview: 'Whichli publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Polls API. Tagged areas include Photo Poll, Visual Voting, No Sign Up, and Web App.


  The Whichli catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whichli''s developer surface includes API reference and 15 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Whichli API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: whichli-com-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 67.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Whichli Domain Security
  slug: whichli-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whichli-com
tags:
- Photo Poll
- Visual Voting
- No Sign Up
- Web App
website: https://whichli.com/
---
