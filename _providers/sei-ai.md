---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/sei-ai/llms/sei-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sei-ai-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://sei.trustcenter.sprinto.com/
- group: design
  href: https://artifacts.apis.io/sei-ai/lifecycle/sei-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sei-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sei-ai/conformance/sei-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sei-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/sei-ai/hosts/sei-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sei-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sei-ai/integrations/sei-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sei-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sei-ai/vendors/sei-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sei-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seiright.com/
- group: auth
  title: ''
  type: Security
  url: https://www.seiright.com:443/security
- group: docs
  title: ''
  type: Documentation
  url: https://www.seiright.com/blog/guides/pre-close-qc
- group: auth
  href: https://artifacts.apis.io/sei-ai/security/sei-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sei-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sei-ai/security/sei-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sei-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seiright.com/
- group: company
  title: ''
  type: Blog
  url: https://www.seiright.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.seiright.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seiright.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.seiright.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.seiright.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.seiright.com/security
created: '2026-12-23'
description: 'Sei AI (Sei Software Technologies Inc., a Delaware corporation backed by Y Combinator) builds UMOS, the Unified Mortgage Orchestration System: AI voice agents, document intelligence and call monitoring for mortgage lenders, servicers and banks, running origination desks (lead response, POS, indexing, income, conditions, fraud, TRID, pre-close QC) and servicing work on a shared loan graph, writing results back into the lender''s LOS and CRM. It publishes no public developer API; its site serves an llms.txt index, markdown twins of every page and a WebMCP manifest of browser-exposed tools.'
image: https://www.seiright.com/opengraph-image?9178491bf2a04608
layout: provider
mcp_servers:
- description: MCP server; 8 tools listed.
  name: Sei AI MCP manifest (WebMCP)
  slug: sei-ai-mcp-manifest-webmcp
modified: '2026-12-23'
name: Sei AI
nav: Providers
network: true
overview: 'Sei AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Artificial Intelligence, Voice Agents, and Document Intelligence.


  Sei AI''s developer surface includes documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Sei AI Plans Pricing
  plan_count: 0
  slug: sei-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Sei AI Rate Limits
  slug: sei-ai-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 17.9
      score: 31.7
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sei AI Domain Security
  slug: sei-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sei AI Trust Center
  slug: sei-ai-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: sei-ai
tags:
- Company
- Mortgage
- Artificial Intelligence
- Voice Agents
- Document Intelligence
- Financial Services
- Compliance
- Lending
website: https://www.seiright.com/
---
