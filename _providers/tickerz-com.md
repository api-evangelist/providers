---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Tickerz Agentic Access
  operation_count: 31
  slug: tickerz-com-agentic-access
  summary_line: 31 operations · 4 acting
api_count: 1
apis:
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: 'Call the next print of an index. Points only: no money, no prizes. Graded on the number as first published.'
  name: Tickerz Arena API
  slug: tickerz-com-arena-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: The Assets API from Tickerz — 2 operation(s) for assets.
  name: Tickerz Assets API
  slug: tickerz-com-assets-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: The Changelog API from Tickerz — 1 operation(s) for changelog.
  name: Tickerz Changelog API
  slug: tickerz-com-changelog-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: 'The Tickerz Index: every index, its daily print (the Close), and the proof in Bitcoin.'
  name: Tickerz Index API
  slug: tickerz-com-index-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: 'Deeper reads of the same record, built to be paid per call over x402. Closed for now: each route answers 503 with error tier_closed until the tier opens.'
  name: Tickerz Machine tier API
  slug: tickerz-com-machine-tier-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: 'The referee: one on-chain attention question per crypto event, graded at 24 hours against three nulls, Tickerz included.'
  name: Tickerz Questions API
  slug: tickerz-com-questions-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: The Receipts API from Tickerz — 4 operation(s) for receipts.
  name: Tickerz Receipts API
  slug: tickerz-com-receipts-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: The Status API from Tickerz — 1 operation(s) for status.
  name: Tickerz Status API
  slug: tickerz-com-status-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: Everything Tickerz publishes, newest first.
  name: Tickerz Tape API
  slug: tickerz-com-tape-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: The Terminal API from Tickerz — 1 operation(s) for terminal.
  name: Tickerz Terminal API
  slug: tickerz-com-terminal-api
- baseURL: https://tickerz.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Tickerz — 2 operation(s) for webhooks.
  name: Tickerz Webhooks API
  slug: tickerz-com-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Tickerz Com Webhooks
  slug: tickerz-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tickerz-com/capabilities/tickerz-com-capability-edges.yml
  title: Tickerz Business Capability Map
  type: CapabilityMap
  url: capabilities/tickerz-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tickerz-com/agentic-access/tickerz-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickerz-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tickerz-com/plans/tickerz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickerz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tickerz-com/rules/tickerz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tickerz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tickerz-com/json-ld/tickerz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickerz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickerz-com/vocabulary/tickerz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickerz-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tickerz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tickerz-com/asyncapi/tickerz-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tickerz-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tickerz-com/data-model/tickerz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickerz-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tickerz-com/changelog/tickerz-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tickerz-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tickerz-com/security/tickerz-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tickerz-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tickerz-com/errors/tickerz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickerz-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickerz-com/conformance/tickerz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickerz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickerz-com/llms/tickerz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickerz-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tickerz-com/well-known/tickerz-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickerz-com-security.txt
- group: auth
  href: https://artifacts.apis.io/tickerz-com/well-known/tickerz-com-oracle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tickerz-com-oracle-security.txt
- group: agent
  href: https://artifacts.apis.io/tickerz-com/well-known/tickerz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickerz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickerz-com/hosts/tickerz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickerz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickerz-com/vendors/tickerz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickerz-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://tickerz.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickerz.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://tickerz.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://tickerz.com/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickerz.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tickerz.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://tickerz.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tickerzhq
- group: docs
  title: ''
  type: Documentation
  url: https://tickerz.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tickerz.com/changelog
- group: auth
  href: https://artifacts.apis.io/tickerz-com/security/tickerz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tickerz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tickerz-com/security/tickerz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickerz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickerz.com/
created: '2026-11-26'
description: Tickerz provides data-driven indexes for crypto and stock assets, turning fringe data into actionable scores. Their platform aggregates market, blockchain, and economic data to generate unique trading indexes and scores, supporting licensing, settlement, and trading through venues. The service offers APIs for indices, datasets, and receipts, enabling developers to integrate real-time market insights into applications.
image: https://tickerz.com/opengraph-image?v=6
json_schemas:
- name: ChangelogResponse
  property_count: 6
  slug: tickerz-com-changelog-response
- name: CloseResponse
  property_count: 10
  slug: tickerz-com-close-response
- name: IndexDetailResponse
  property_count: 20
  slug: tickerz-com-index-detail-response
- name: ListingKit
  property_count: 25
  slug: tickerz-com-listing-kit
- name: ReceiptProof
  property_count: 11
  slug: tickerz-com-receipt-proof
- name: StatusResponse
  property_count: 7
  slug: tickerz-com-status-response
jsonld:
- class_count: 24
  name: Tickerz Com Context
  property_count: 160
  slug: tickerz-com-context
layout: provider
modified: '2026-11-26'
name: Tickerz
nav: Providers
network: true
overview: 'Tickerz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Arena API, Assets API, Changelog API, and 8 more. Tagged areas include Company, Finance, Cryptocurrency, Data, and Index.


  The Tickerz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tickerz''s developer surface includes changelog, sandbox, pricing, documentation, API reference, and 27 more developer resources.'
plans:
- name: Tickerz Plans Pricing
  plan_count: 1
  slug: tickerz-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Tickerz API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 7
  slug: tickerz-com-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 25.0
    discoverability: 85.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tickerz Domain Security
  slug: tickerz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tickerz Vulnerability Disclosure
  slug: tickerz-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: tickerz-com-answer-question
  slug: tickerz-com-answer-question
  url: https://artifacts.apis.io/tickerz-com/skills/tickerz-com-answer-question.md
- name: tickerz-com-forecast-arena
  slug: tickerz-com-forecast-arena
  url: https://artifacts.apis.io/tickerz-com/skills/tickerz-com-forecast-arena.md
- name: tickerz-com-webhooks-subscribe-and-confirm
  slug: tickerz-com-webhooks-subscribe-and-confirm
  url: https://artifacts.apis.io/tickerz-com/skills/tickerz-com-webhooks-subscribe-and-confirm.md
slug: tickerz-com
tags:
- Company
- Finance
- Cryptocurrency
- Data
- Index
website: https://tickerz.com/
---
