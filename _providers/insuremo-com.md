---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://portal-gw.insuremo.com
  baseurl_source: declared
  description: insureMO's API platform of 2,500+ atomic insurance APIs covering product, quote, proposal, policy, endorsement, billing, claims and servicing, plus non-insurance (workflow, document, communication, pa
  name: insureMO API Platform
  slug: insuremo-api
artifact_total: 14
collections:
- collection_type: postman
  name: InsureMO API
  slug: postman-insuremo-com-api-sample
common:
- group: auth
  href: https://artifacts.apis.io/insuremo-com/authentication/insuremo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insuremo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/insuremo-com/scopes/insuremo-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/insuremo-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/rules/insuremo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/insuremo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/json-ld/insuremo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insuremo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/insuremo-com/vocabulary/insuremo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insuremo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/data-model/insuremo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insuremo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/insuremo-com/conformance/insuremo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insuremo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insuremo-com/well-known/insuremo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insuremo-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/insuremo-com/llms/insuremo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insuremo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/insuremo-com/mcp/insuremo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/insuremo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/insuremo-com/hosts/insuremo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insuremo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/insuremo-com/vendors/insuremo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insuremo-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://insuremo.com/en/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InsureMO
- group: auth
  href: https://artifacts.apis.io/insuremo-com/security/insuremo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insuremo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insuremo.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.insuremo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.insuremo.com/
- group: company
  title: ''
  type: Blog
  url: https://insuremo.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insuremo.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insuremo.com/en/site-terms
- group: commercial
  href: https://artifacts.apis.io/insuremo-com/terms/insuremo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/insuremo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/insuremo-com/privacy/insuremo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/insuremo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/insuremo-com/eligibility/insuremo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/insuremo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/insuremo-com/ai-preferences/insuremo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/insuremo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/insuremo-com/data-license/insuremo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/insuremo-com-data-license.yml
created: '2026-10-28'
description: InsureMo provides an AI‑ready insurance middle‑office platform offering API, data, and AI services for insurers, channels, tech companies, and partners. The platform includes pre‑built agent capabilities, rule checking, and integration tools to accelerate product development and digital distribution. It aims to modernize core insurance processes, enable ecosystem connectivity, and support AI‑driven workflows across the insurance value chain.
image: https://insuremo.com/og-default.jpg
json_schemas:
- name: PostApiPlatformPaCorePolicyfeeinfoV1CreateRequest
  property_count: 19
  slug: insuremo-com-post-api-platform-pa-core-policyfeeinfo-v1-create-request
- name: PostApiPlatformPaCorePolicyfeeinfoV1UpdateRequest
  property_count: 23
  slug: insuremo-com-post-api-platform-pa-core-policyfeeinfo-v1-update-request
- name: PostApiPlatformProposalCorePrepayV1CreateRequest
  property_count: 19
  slug: insuremo-com-post-api-platform-proposal-core-prepay-v1-create-request
- name: PostProposalUnderwritingManualSaveRequest
  property_count: 15
  slug: insuremo-com-post-proposal-underwriting-manual-save-request
- name: PostProposalUnderwritingManualSaveTrackRequest
  property_count: 12
  slug: insuremo-com-post-proposal-underwriting-manual-save-track-request
- name: PostProposalUnderwritingManualUpdateRequest
  property_count: 19
  slug: insuremo-com-post-proposal-underwriting-manual-update-request
jsonld:
- class_count: 44
  name: Insuremo Com Context
  property_count: 87
  slug: insuremo-com-context
layout: provider
mcp_servers:
- description: Official remote MCP server (serverInfo docs-mcp-server 1.0.0) that lets AI coding assistants list, search, read and download insureMO documentation. It is a documentation server, not a transactional i
  name: insureMO Docsite MCP Server
  slug: insuremo-docsite-mcp-server
modified: '2026-11-19'
name: insureMO
nav: Providers
network: true
overview: 'insureMO is listed with 1 API on the [APIs.io](https://apis.io/) network: API Platform. Tagged areas include Company, Insurance, Artificial Intelligence, and Platform.


  The insureMO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  insureMO''s developer surface includes authentication, documentation, engineering blog, and 23 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: insureMO API Rules
  rule_count: 35
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 2
  slug: insuremo-com-rules
scopes:
- name: insureMO Scopes
  scope_count: 3
  slug: insuremo-com-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.93
      facet: regulatory
      mean: 16.6
      score: 29.5
      weight: 0.15
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.15
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 37.6
    discoverability: 68.3
    operational_transparency: 4.8
  previous_composite: 33.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insuremo-com/insuremo-com-2026-11-03T133913.png
security:
- kind: authentication
  name: insureMO Authentication
  slug: insuremo-com-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: insureMO Domain Security
  slug: insuremo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: insuremo-com
tags:
- Company
- Insurance
- Artificial Intelligence
- Platform
website: https://insuremo.com
---
