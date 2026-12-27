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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Horus BI Lumo platform, providing data access, tenant management, and AI features.
  name: Horus BI REST API
  slug: horus-bi-rest-api
- baseURL: https://api.horusbi.com.br
  baseurl_source: declared
  description: 'Horus BI API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Horus BI API
  slug: horusbi-com-br-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/horusbi-com-br/rules/horusbi-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/horusbi-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/horusbi-com-br/json-ld/horusbi-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/horusbi-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/horusbi-com-br/vocabulary/horusbi-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/horusbi-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/horusbi-com-br/data-model/horusbi-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/horusbi-com-br-data-model.yml
- group: build
  href: https://artifacts.apis.io/horusbi-com-br/cli/horusbi-com-br-cli.yml
  title: ''
  type: CLI
  url: cli/horusbi-com-br-cli.yml
- group: design
  href: https://artifacts.apis.io/horusbi-com-br/conformance/horusbi-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/horusbi-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/horusbi-com-br/llms/horusbi-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horusbi-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/horusbi-com-br/well-known/horusbi-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/horusbi-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/horusbi-com-br/hosts/horusbi-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/horusbi-com-br-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://horusbi.com.br/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://hec.horusbi.com.br/auth/signup/495df6373ce5f33a7dc424fa835ca8d28025fac301bfb0a2fcc0a50bd72a55ec
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://horusbi.com.br/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://horusbi.com.br/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.horusbi.com.br/
- group: auth
  href: https://artifacts.apis.io/horusbi-com-br/security/horusbi-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horusbi-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://horusbi.com.br/
coverage:
  checked: '2026-11-11'
  detail: Documentation provides a Base URL but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.horusbi.com.br/api/spec
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Horus BI provides a complete Business Intelligence platform offering ETL, managed data warehouse, dashboards, AI agents, and integration capabilities in a subscription model. The solution connects to ERP systems, processes data securely, and delivers insights via web, iOS, and Android applications, targeting enterprises across Brazil.
image: https://www.horusbi.com.br/assets/og.png
json_schemas:
- name: GetTenantAiLimitResponse
  property_count: 1
  slug: horusbi-com-br-get-tenant-ai-limit-response
- name: PatchTenantFilesIdRequest
  property_count: 1
  slug: horusbi-com-br-patch-tenant-files-id-request
- name: PostLumoAlertasRequest
  property_count: 5
  slug: horusbi-com-br-post-lumo-alertas-request
- name: PostTenantAiChatRequest
  property_count: 4
  slug: horusbi-com-br-post-tenant-ai-chat-request
- name: PostTenantAiChatResponse
  property_count: 2
  slug: horusbi-com-br-post-tenant-ai-chat-response
- name: PostTenantAiThreadsThreadidCancelResponse
  property_count: 1
  slug: horusbi-com-br-post-tenant-ai-threads-threadid-cancel-response
jsonld:
- class_count: 11
  name: Horusbi Com Br Context
  property_count: 19
  slug: horusbi-com-br-context
layout: provider
modified: '2026-11-11'
name: Horus BI
nav: Providers
network: true
overview: 'Horus BI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business Intelligence, Data Platform, Software-as-a-Service, Brazil, and Analytics.


  The Horus BI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Horus BI''s developer surface includes CLI, signup flow, engineering blog, documentation, and 12 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Horus BI API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: horusbi-com-br-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 26.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/horusbi-com-br/horusbi-com-br-2026-12-08T215049.png
security:
- kind: domain-security
  name: Horus BI Domain Security
  slug: horusbi-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: horusbi-com-br
tags:
- Business Intelligence
- Data Platform
- Software-as-a-Service
- Brazil
- Analytics
website: https://horusbi.com.br/
---
