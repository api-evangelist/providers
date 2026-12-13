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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: LotsTeam is an AI‑powered product‑ops platform offering APIs for feature requests, support messages, and user feedback integration.
  name: LotsTeam API
  slug: lotsteam-api
- description: 'LotsTeam API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LotsTeam API
  slug: lots-team-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/lots-team/capabilities/lots-team-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lots-team-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lots-team/well-known/lots-team-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-team-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-team/plans/lots-team-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-team-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-team/rules/lots-team-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-team-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-team/json-ld/lots-team-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-team-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-team/vocabulary/lots-team-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-team-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-team/data-model/lots-team-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-team-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: auth
  href: https://artifacts.apis.io/lots-team/authentication/lots-team-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lots-team-authentication.yml
- group: design
  href: https://artifacts.apis.io/lots-team/conformance/lots-team-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-team-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-team/llms/lots-team-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-team-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-team/well-known/lots-team-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-team-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-team/well-known/lots-team-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-team-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-team/hosts/lots-team-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-team/vendors/lots-team-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-team-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://lots.team/help
- group: operate
  title: ''
  type: ChangeLog
  url: https://lots.team/features/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.lots.team
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.team/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://lots.team/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lots.team/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lots.team`
- group: auth
  href: https://artifacts.apis.io/lots-team/security/lots-team-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-team-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-team/security/lots-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.team/
coverage:
  checked: '2026-11-17'
  detail: Docs at https://api.lots.team/docs are a JavaScript‑rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://api.lots.team/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: LotsTeam is an AI‑powered product‑ops platform that lets founders and small product teams collect feature requests, support messages and user feedback directly from their website. The tool turns these inputs into tasks, lets teams prioritize, and automatically publishes shipped updates. It integrates with ChatGPT, Claude and other AI agents, offering a seamless workflow without needing separate API keys. Pricing starts at $9 per project per month, with higher tiers for multiple projects and advanced features.
image: https://lots.team/og-image.png
json_schemas:
- name: GetApiV1LotsteamEndpointResponse
  property_count: 3
  slug: lots-team-get-api-v1-lotsteam-endpoint-response
- name: PostApiV1LotsteamChangelogRequest
  property_count: 3
  slug: lots-team-post-api-v1-lotsteam-changelog-request
- name: PostApiV1LotsteamFeedbackRequest
  property_count: 10
  slug: lots-team-post-api-v1-lotsteam-feedback-request
- name: PostApiV1LotsteamSupportProjectsProjectidRequestsRequest
  property_count: 7
  slug: lots-team-post-api-v1-lotsteam-support-projects-projectid-requests-request
jsonld:
- class_count: 4
  name: Lots Team Context
  property_count: 19
  slug: lots-team-context
layout: provider
modified: '2026-11-17'
name: LotsTeam
nav: Providers
network: true
overview: 'LotsTeam is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Product Ops, Artificial Intelligence, Feedback, Software-as-a-Service, and Startups.


  The LotsTeam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsTeam''s developer surface includes authentication, support, changelog, engineering blog, pricing, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: LotsTeam Plans Pricing
  plan_count: 4
  slug: lots-team-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LotsTeam API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 1
  slug: lots-team-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 33.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.03
  coverage:
    artifact_dirs: 23
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.1
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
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
    score: 20.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lots-team/lots-team-2026-12-08T225354.png
security:
- kind: authentication
  name: LotsTeam Authentication
  slug: lots-team-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LotsTeam Domain Security
  slug: lots-team-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsTeam Vulnerability Disclosure
  slug: lots-team-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lots-team
tags:
- Product Ops
- Artificial Intelligence
- Feedback
- Software-as-a-Service
- Startups
website: https://lots.team/
---
