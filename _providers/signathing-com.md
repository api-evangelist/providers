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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Signathing API for e‑signature operations.
  name: Signathing API
  slug: signathing-api
- baseURL: https://signathing.com/api/v1
  baseurl_source: declared
  description: '100 documents a month are free. After that each document sent draws down a prepaid balance: $0.06 (101 to 500), $0.03 (501 to 3,000), $0.025 (3,001+). Amounts in responses are in tenths of a cent (100'
  name: Signathing API V1 API
  slug: signathing-api-v1-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/signathing-com/rules/signathing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/signathing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/json-ld/signathing-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signathing-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/signathing-com/vocabulary/signathing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signathing-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/data-model/signathing-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signathing-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/errors/signathing-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signathing-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signathing-com/conformance/signathing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signathing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signathing-com/mcp/signathing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signathing-com-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/signathing-com/plans/signathing-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/signathing-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://signathing.com/security
- group: agent
  href: https://artifacts.apis.io/signathing-com/llms/signathing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signathing-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/signathing-com/well-known/signathing-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/signathing-com-security.txt
- group: agent
  href: https://artifacts.apis.io/signathing-com/well-known/signathing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/signathing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/signathing-com/hosts/signathing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signathing-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://signathing.com/security
- group: start
  title: ''
  type: Login
  url: https://signathing.com/dashboard/sign-in
- group: auth
  href: https://artifacts.apis.io/signathing-com/security/signathing-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/signathing-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/signathing-com/security/signathing-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/signathing-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/signathing-com/security/signathing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signathing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signathing.com
- group: docs
  title: ''
  type: Documentation
  url: https://signathing.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://signathing.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signathing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signathing.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://signathing.com/blog
- group: operate
  title: ''
  type: Support
  url: https://signathing.com/contact
created: '2026-11-24'
description: Signathing provides free e-signature services allowing unlimited documents to be signed electronically with a certified audit trail. Users can upload PDFs, place signature fields, and send signing links without needing accounts. The platform offers a REST API, webhooks, and MCP tools for integration, supporting unlimited free signatures per month and pay‑as‑you‑go pricing thereafter. It targets freelancers, contractors, landlords, and small businesses, emphasizing ease of use, legal compliance, and open access.
image: https://signathing.com/opengraph-image
json_schemas:
- name: Billing
  property_count: 3
  slug: signathing-com-billing
- name: Document
  property_count: 21
  slug: signathing-com-document
jsonld:
- class_count: 4
  name: Signathing Com Context
  property_count: 47
  slug: signathing-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at signathing.com.
  name: Signathing MCP Server
  slug: signathing-com-mcp-yml
modified: '2026-11-24'
name: Signathing
nav: Providers
network: true
overview: 'Signathing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Company, E-Signature, Free, and Document Management.


  The Signathing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Signathing''s developer surface includes documentation, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Signathing Plans Pricing
  plan_count: 3
  slug: signathing-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Signathing API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: signathing-com-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.26
  coverage:
    artifact_dirs: 18
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 16.7
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Signathing Domain Security
  slug: signathing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Signathing Vulnerability Disclosure
  slug: signathing-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Signathing Trust Center
  slug: signathing-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: signathing-com
tags:
- Company
- E-Signature
- Free
- Document Management
website: https://signathing.com
---
