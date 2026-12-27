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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Formless Agentic Access
  operation_count: 5
  slug: formless-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://share-ddn.formless.xyz
  baseurl_source: declared
  description: The Account Management API from Formless, for account management.
  name: Formless Account Management API
  slug: formless-account-management-api
- baseURL: https://share-ddn.formless.xyz
  baseurl_source: declared
  description: The Payouts API from Formless, for payouts.
  name: Formless Payouts API
  slug: formless-payouts-api
- baseURL: https://share-ddn.formless.xyz
  baseurl_source: declared
  description: The Revenue Sharing API from Formless, for revenue sharing.
  name: Formless Revenue Sharing API
  slug: formless-revenue-sharing-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/formless/agentic-access/formless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formless-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/formless/rules/formless-rules.yml
  title: ''
  type: Spectral
  url: rules/formless-rules.yml
- group: design
  href: https://artifacts.apis.io/formless/json-ld/formless-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formless-context.jsonld
- group: design
  href: https://artifacts.apis.io/formless/vocabulary/formless-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formless-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formless/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formless/data-model/formless-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formless-data-model.yml
- group: design
  href: https://artifacts.apis.io/formless/conformance/formless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formless-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formless/llms/formless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formless-llms.txt
- group: other
  href: https://artifacts.apis.io/formless/a2a/formless-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/formless-a2a.yml
- group: agent
  href: https://artifacts.apis.io/formless/well-known/formless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formless-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formless.xyz/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formless.xyz/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formless-eng
- group: company
  title: ''
  type: Blog
  url: https://formless.xyz/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formless.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.formless.xyz/llms.txt
- group: auth
  href: https://artifacts.apis.io/formless/authentication/formless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formless-authentication.yml
- group: other
  href: https://artifacts.apis.io/formless/vendors/formless-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/formless-vendors.yml
- group: other
  href: https://artifacts.apis.io/formless/hosts/formless-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/formless-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://formless.xyz
- group: auth
  href: https://artifacts.apis.io/formless/security/formless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formless-domain-security.yml
coverage:
  checked: '2026-12-02'
  detail: The provider's website https://formless.io returns HTML only and no OpenAPI, GraphQL, or other machine‑readable API specifications were discovered.
  evidence:
  - status: 404
    url: https://formless.io/openapi.json
  - status: 404
    url: https://formless.io/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Formless is a technology company focused on illuminating true human purpose through innovative platforms. They created the SHARE Protocol and operate the share.stream service, aiming to connect creators and audiences in a decentralized ecosystem.
image: https://formless.xyz/OGP.png
json_schemas:
- name: ContractsCreateResponse
  property_count: 3
  slug: formless-contracts-create-response
- name: IdentityGetByEmailResponse
  property_count: 3
  slug: formless-identity-get-by-email-response
- name: PayoutsBatchQueryResponse
  property_count: 3
  slug: formless-payouts-batch-query-response
- name: PayoutsResponse
  property_count: 3
  slug: formless-payouts-response
- name: SplitsFetchDataResponse
  property_count: 3
  slug: formless-splits-fetch-data-response
jsonld:
- class_count: 17
  name: Formless Context
  property_count: 43
  slug: formless-context
layout: provider
modified: '2026-12-01'
name: Formless
nav: Providers
network: true
overview: 'Formless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account Management API, Payouts API, and Revenue Sharing API. Tagged areas include Smart Contracts, Payments, Revenue Sharing, and Blockchain.


  The Formless catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Formless'' developer surface includes engineering blog, documentation, API reference, authentication, and 17 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Formless API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: formless-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 33.2
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 32.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formless/formless-2026-12-08T210512.png
security:
- kind: authentication
  name: Formless Authentication
  slug: formless-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Formless Domain Security
  slug: formless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: formless-payout-execute-and-query
  slug: formless-payout-execute-and-query
  url: https://artifacts.apis.io/formless/skills/formless-payout-execute-and-query.md
- name: formless-revenue-sharing-create
  slug: formless-revenue-sharing-create
  url: https://artifacts.apis.io/formless/skills/formless-revenue-sharing-create.md
slug: formless
tags:
- Smart Contracts
- Payments
- Revenue Sharing
- Blockchain
website: https://formless.xyz
---
