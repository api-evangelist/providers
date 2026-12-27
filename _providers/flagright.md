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
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 40.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox.api.flagright.com
  baseurl_source: declared
  description: Flagright API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Flagright API
  slug: flagright-api
artifact_total: 11
asyncapis:
- description: ''
  name: Flagright Webhooks
  slug: flagright-webhooks
common:
- group: design
  href: https://artifacts.apis.io/flagright/rules/flagright-rules.yml
  title: ''
  type: Spectral
  url: rules/flagright-rules.yml
- group: design
  href: https://artifacts.apis.io/flagright/json-ld/flagright-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flagright-context.jsonld
- group: design
  href: https://artifacts.apis.io/flagright/vocabulary/flagright-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flagright-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flagright/asyncapi/flagright-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flagright-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flagright/data-model/flagright-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flagright-data-model.yml
- group: design
  href: https://artifacts.apis.io/flagright/conformance/flagright-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flagright-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flagright/llms/flagright-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flagright-llms.txt
- group: agent
  href: https://artifacts.apis.io/flagright/mcp/flagright-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flagright-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flagright/well-known/flagright-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flagright-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/flagright/well-known/flagright-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flagright-well-known.yml
- group: other
  href: https://artifacts.apis.io/flagright/hosts/flagright-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flagright-hosts.yml
- group: other
  href: https://artifacts.apis.io/flagright/vendors/flagright-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flagright-vendors.yml
- group: build
  href: https://artifacts.apis.io/flagright/packages/flagright-packages.yml
  title: ''
  type: SDKs
  url: packages/flagright-packages.yml
- group: build
  href: https://artifacts.apis.io/flagright/packages/flagright-packages.yml
  title: ''
  type: Packages
  url: packages/flagright-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.flagright.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flagright.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.flagright.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flagright.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.flagright.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flagright.com/framl-api/api-reference/introduction/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flagright.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flagright.com/api-reference/introduction/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flagright
- group: auth
  href: https://artifacts.apis.io/flagright/security/flagright-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flagright-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flagright.com
created: '2026-12-16'
description: Flagright provides an AI‑native platform that modernizes anti‑money‑laundering (AML) compliance for financial institutions. Its solution enables real‑time monitoring, screening, and reporting of suspicious activity, leveraging machine learning to reduce false positives and streamline regulatory reporting. Flagright serves banks, fintechs, and crypto firms worldwide, offering a cloud‑based, scalable service that integrates via APIs and a web dashboard. The platform emphasizes data privacy, security, and compliance with global AML regulations, helping clients meet KYC, CTF and other statutory requirements efficiently.
image: https://cdn.prod.website-files.com/64f420094266acf96b6d3f84/6a3239a7f4c6ce1909c39e1c_9dbc001dae4bb4ea8b26126130ec8366_Flagright%20Open%20Graph%20Image.png
json_schemas:
- name: GetBusinessUserUseridResponse
  property_count: 36
  slug: flagright-get-business-user-userid-response
- name: GetBusinessUsersUseridResponse
  property_count: 32
  slug: flagright-get-business-users-userid-response
- name: GetConsumerUserUseridResponse
  property_count: 39
  slug: flagright-get-consumer-user-userid-response
- name: GetConsumerUsersUseridResponse
  property_count: 39
  slug: flagright-get-consumer-users-userid-response
- name: GetTransactionsTransactionidResponse
  property_count: 27
  slug: flagright-get-transactions-transactionid-response
jsonld:
- class_count: 5
  name: Flagright Context
  property_count: 66
  slug: flagright-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.flagright.com.
  name: Flagright MCP Server
  slug: flagright-mcp-yml
modified: '2026-12-16'
name: Flagright
nav: Providers
network: true
overview: 'Flagright is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, AML, Compliance, Artificial Intelligence, and Financial Services.


  The Flagright catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Flagright''s developer surface includes support, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Flagright API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: flagright-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 35.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 33.1
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 21.4
  previous_composite: 37.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flagright Domain Security
  slug: flagright-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flagright
tags:
- Fintech
- AML
- Compliance
- Artificial Intelligence
- Financial Services
website: https://flagright.com
---
