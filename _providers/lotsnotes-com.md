---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Shared knowledge base API for teams and AI agents.
  name: LotsNotes API
  slug: lotsnotes-api
- description: 'LotsNotes API as documented publicly: 95 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LotsNotes API
  slug: lotsnotes-com-api
artifact_total: 13
common:
- group: docs
  title: ''
  type: Documentation
  url: https://api.lotsnotes.com/docs
- group: commercial
  href: https://artifacts.apis.io/lotsnotes-com/plans/lotsnotes-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lotsnotes-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/rules/lotsnotes-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lotsnotes-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/json-ld/lotsnotes-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lotsnotes-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/vocabulary/lotsnotes-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lotsnotes-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/data-model/lotsnotes-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lotsnotes-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lotsnotes-com/changelog/lotsnotes-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lotsnotes-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lotsnotes-com/conformance/lotsnotes-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lotsnotes-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lotsnotes-com/llms/lotsnotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lotsnotes-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsnotes-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsnotes-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lotsnotes-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lotsnotes-com/well-known/lotsnotes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lotsnotes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lotsnotes-com/hosts/lotsnotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lotsnotes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lotsnotes-com/vendors/lotsnotes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lotsnotes-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.lotsnotes.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lotsnotes.com/changelog
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/security/lotsnotes-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lotsnotes-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lotsnotes-com/security/lotsnotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lotsnotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lotsnotes.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.lotsnotes.com/docs.md
- group: company
  title: ''
  type: Blog
  url: https://lotsnotes.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://lotsnotes.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.lotsnotes.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lotstech.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lotstech.com/terms-of-service
coverage:
  checked: '2026-11-17'
  detail: Documentation is provided as markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is available.
  evidence:
  - status: 200
    url: https://api.lotsnotes.com/docs.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LotsNotes provides a shared knowledge base for businesses, enabling AI agents and team members to access consistent, up‑to‑date business context, positioning, pricing, and rules. It centralises notes, playbooks, and client information so AI assistants like Claude, ChatGPT, and others can act with a unified understanding of the company.
image: https://lotsnotes.com/opengraph-image
json_schemas:
- name: GetApiV1LotsnotesContextNotesNoteidResponse
  property_count: 3
  slug: lotsnotes-com-get-api-v1-lotsnotes-context-notes-noteid-response
- name: PatchApiV1LotsnotesFoldersFolderidRequest
  property_count: 2
  slug: lotsnotes-com-patch-api-v1-lotsnotes-folders-folderid-request
- name: PostApiV1LotsnotesBlocksRequest
  property_count: 1
  slug: lotsnotes-com-post-api-v1-lotsnotes-blocks-request
- name: PostApiV1LotsnotesLabelRequest
  property_count: 2
  slug: lotsnotes-com-post-api-v1-lotsnotes-label-request
- name: PutApiV1LotsnotesBlockIdRequest
  property_count: 1
  slug: lotsnotes-com-put-api-v1-lotsnotes-block-id-request
- name: PutApiV1LotsnotesNotesIdBlocksReorderRequest
  property_count: 1
  slug: lotsnotes-com-put-api-v1-lotsnotes-notes-id-blocks-reorder-request
jsonld:
- class_count: 10
  name: Lotsnotes Com Context
  property_count: 10
  slug: lotsnotes-com-context
layout: provider
modified: '2026-11-17'
name: LotsNotes
nav: Providers
network: true
overview: 'LotsNotes is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Base, Business Tools, Collaboration, and Software-as-a-Service.


  The LotsNotes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsNotes'' developer surface includes documentation, changelog, API reference, engineering blog, pricing, support, and 21 more developer resources.'
plans:
- name: LotsNotes Plans Pricing
  plan_count: 2
  slug: lotsnotes-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: LotsNotes API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: lotsnotes-com-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 15.1
      score: 28.2
      weight: 0.15
    base: 35.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.72
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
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
    score: 28.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lotsnotes-com/lotsnotes-com-2026-12-08T225359.png
security:
- kind: domain-security
  name: LotsNotes Domain Security
  slug: lotsnotes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsNotes Vulnerability Disclosure
  slug: lotsnotes-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lotsnotes-com
tags:
- Artificial Intelligence
- Knowledge Base
- Business Tools
- Collaboration
- Software-as-a-Service
website: https://lotsnotes.com/
---
