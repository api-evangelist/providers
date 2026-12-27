---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: NextBid Agentic Access
  operation_count: 5
  slug: nextbid-us-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.nextbid.us
  baseurl_source: declared
  description: The Account API from NextBid — 2 operation(s) for account.
  name: NextBid Account API
  slug: nextbid-us-account-api
- baseURL: https://api.nextbid.us
  baseurl_source: declared
  description: The Health API from NextBid — 1 operation(s) for health.
  name: NextBid Health API
  slug: nextbid-us-health-api
- baseURL: https://api.nextbid.us
  baseurl_source: declared
  description: The Opportunities API from NextBid — 1 operation(s) for opportunities.
  name: NextBid Opportunities API
  slug: nextbid-us-opportunities-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/nextbid-us/agentic-access/nextbid-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nextbid-us-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nextbid-us/plans/nextbid-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nextbid-us-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nextbid-us/rules/nextbid-us-rules.yml
  title: ''
  type: Spectral
  url: rules/nextbid-us-rules.yml
- group: design
  href: https://artifacts.apis.io/nextbid-us/json-ld/nextbid-us-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nextbid-us-context.jsonld
- group: design
  href: https://artifacts.apis.io/nextbid-us/vocabulary/nextbid-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nextbid-us-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nextbid-us/data-model/nextbid-us-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nextbid-us-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://nextbid.us/terms
- group: design
  href: https://artifacts.apis.io/nextbid-us/conformance/nextbid-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nextbid-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nextbid-us/llms/nextbid-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nextbid-us-llms.txt
- group: agent
  href: https://artifacts.apis.io/nextbid-us/mcp/nextbid-us-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nextbid-us-mcp.yml
- group: auth
  href: https://artifacts.apis.io/nextbid-us/well-known/nextbid-us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nextbid-us-security.txt
- group: agent
  href: https://artifacts.apis.io/nextbid-us/well-known/nextbid-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nextbid-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/nextbid-us/hosts/nextbid-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextbid-us-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://nextbid.us/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nextbid.us/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://nextbid.us/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nextbid.us/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nextbid.us/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.nextbid.us</code
- group: docs
  title: ''
  type: APIReference
  url: https://nextbid.us/docs
- group: auth
  href: https://artifacts.apis.io/nextbid-us/authentication/nextbid-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextbid-us-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nextbid-us/security/nextbid-us-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nextbid-us-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nextbid-us/security/nextbid-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextbid-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextbid.us/
created: '2026-11-19'
description: NextBid provides a Data API that enables small businesses to discover and compete for federal, state, and local government contracts. The platform aggregates public bid records, offers searchable set‑aside opportunities, and delivers structured data for AI integration. It includes a 14‑day trial, usage limits, and comprehensive documentation for developers.
image: https://nextbid.us/img/logo-512.png
jsonld:
- class_count: 1
  name: Nextbid Us Context
  property_count: 15
  slug: nextbid-us-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.nextbid.us requiring an API key.
  name: NextBid MCP Server
  slug: nextbid-us-mcp-yml
modified: '2026-11-19'
name: NextBid
nav: Providers
network: true
overview: 'NextBid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Health API, and Opportunities API. Tagged areas include Government Bids, Small Business, Procurement, Artificial Intelligence, and Set‑asides.


  The NextBid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NextBid''s developer surface includes pricing, API reference, authentication, and 21 more developer resources.'
plans:
- name: NextBid Plans Pricing
  plan_count: 2
  slug: nextbid-us-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: NextBid API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: nextbid-us-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 13.3
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.11
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NextBid Authentication
  slug: nextbid-us-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NextBid Domain Security
  slug: nextbid-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NextBid Vulnerability Disclosure
  slug: nextbid-us-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nextbid-us
tags:
- Government Bids
- Small Business
- Procurement
- Artificial Intelligence
- Set‑asides
website: https://nextbid.us/
---
