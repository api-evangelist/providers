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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: IncredibleFi Agentic Access
  operation_count: 6
  slug: incrediblefi-com-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.incrediblefi.com
  baseurl_source: declared
  description: 'Public, zero-PII, read-only discovery surface for AI agents, API directories and researchers: the MCP discovery manifest, the Streamable HTTP MCP endpoint for the personal loan marketplace, llms.txt a'
  name: IncredibleFi Public Read-Only API
  slug: public-read-only-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/incrediblefi-com/agentic-access/incrediblefi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/incrediblefi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/incrediblefi-com/rules/incrediblefi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/incrediblefi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/incrediblefi-com/json-ld/incrediblefi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/incrediblefi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/incrediblefi-com/vocabulary/incrediblefi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/incrediblefi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/incrediblefi-com/data-model/incrediblefi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/incrediblefi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/incrediblefi-com/conformance/incrediblefi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incrediblefi-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/incrediblefi-com/integrations/incrediblefi-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/incrediblefi-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/incrediblefi-com/llms/incrediblefi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incrediblefi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/incrediblefi-com/hosts/incrediblefi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incrediblefi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/incrediblefi-com/vendors/incrediblefi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incrediblefi-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.incrediblefi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incrediblefi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incrediblefi.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.incrediblefi.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/incrediblefi-com/mcp/incrediblefi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/incrediblefi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/incrediblefi-com/security/incrediblefi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incrediblefi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incrediblefi.com/
created: '2026-11-12'
description: 'IncredibleFi is a free loan marketplace, not a lender: it connects borrowers with third-party installment personal loans ($100 to $40,000, 12 to 60 month terms), third-party cash-advance apps, and credit-building tools. Any credit is welcome, it is BBB accredited (A+), and it reports 2.1 million customers served. It publishes an llms.txt and a public Streamable HTTP MCP server (com.incrediblefi/loan-marketplace) at https://www.incrediblefi.com/mcp.'
image: https://www.incrediblefi.com/images/og/home-en.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: incrediblefi-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: incrediblefi-com-json-rpc-response
jsonld:
- class_count: 2
  name: Incrediblefi Com Context
  property_count: 6
  slug: incrediblefi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.incrediblefi.com over streamable HTTP.
  name: IncredibleFi — Personal Loan Marketplace
  slug: incrediblefi-personal-loan-marketplace
modified: '2026-12-17'
name: IncredibleFi
nav: Providers
network: true
overview: 'IncredibleFi publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public Read-Only API. Tagged areas include Consumer Lending, Credit Building, Fintech, Loan Marketplace, and MCP.


  The IncredibleFi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IncredibleFi''s developer surface includes documentation and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: IncredibleFi API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: incrediblefi-com-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.36
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/incrediblefi-com/incrediblefi-com-2026-12-08T220328.png
security:
- kind: domain-security
  name: IncredibleFi Domain Security
  slug: incrediblefi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: incrediblefi-com
tags:
- Consumer Lending
- Credit Building
- Fintech
- Loan Marketplace
- MCP
- Personal Loans
- Research Data
website: https://incrediblefi.com/
---
