---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: B-Green Ventures Agentic Access
  operation_count: 3
  slug: b-green-io-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, protocol 2026-07-28) for b-green.io exposing a read-only ask tool plus feedback, capability-request and contact-sales actions; no credential required.
  name: B-Green Ventures MCP Server
  slug: b-green-io-mcp-server
- baseURL: https://b-green.io
  baseurl_source: declared
  description: The Ask API from B-Green Ventures, for ask.
  name: B-Green Ventures Ask API
  slug: b-green-io-ask-api
- baseURL: https://b-green.io
  baseurl_source: declared
  description: The Mcp API from B-Green Ventures, for mcp.
  name: B-Green Ventures MCP API
  slug: b-green-io-mcp-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/b-green-io/agentic-access/b-green-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/b-green-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/b-green-io/rules/b-green-io-rules.yml
  title: ''
  type: Spectral
  url: rules/b-green-io-rules.yml
- group: design
  href: https://artifacts.apis.io/b-green-io/json-ld/b-green-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/b-green-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/b-green-io/vocabulary/b-green-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/b-green-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/b-green-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/b-green-io/data-model/b-green-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/b-green-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/b-green-io/conventions/b-green-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/b-green-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/b-green-io/conventions/b-green-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/b-green-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/b-green-io/security/b-green-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/b-green-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/b-green-io/errors/b-green-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/b-green-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/b-green-io/conformance/b-green-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/b-green-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/b-green-io/llms/b-green-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/b-green-io-llms.txt
- group: build
  href: https://artifacts.apis.io/b-green-io/mcp/b-green-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/b-green-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/b-green-io/well-known/b-green-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/b-green-io-www-security.txt
- group: auth
  href: https://artifacts.apis.io/b-green-io/well-known/b-green-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/b-green-io-security.txt
- group: agent
  href: https://artifacts.apis.io/b-green-io/well-known/b-green-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/b-green-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/b-green-io/hosts/b-green-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/b-green-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/b-green-io/vendors/b-green-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/b-green-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/b-green-io/security/b-green-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/b-green-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/b-green-io/security/b-green-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/b-green-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://b-green.io/
- group: docs
  title: ''
  type: Documentation
  url: https://b-green.io/agents.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.b-green.io/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.b-green.io/aviso-legal
- group: operate
  title: ''
  type: Contact
  url: https://www.b-green.io/contacto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/b-green-io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.b-green.io/privacidad
created: '2026-12-24'
description: 'B-Green Ventures is a Madrid-based AI company builder that builds and operates its own companies with proprietary software and AI rather than investing from a distance. Its active verticals are qiro, an immigration and international-mobility legaltech/HRTech, and iaworkers, applied-AI training for companies and universities. Its website exposes an agent surface operated by ora (ora.ai): an NLWeb /ask retrieval endpoint and a remote MCP server, both usable without credentials.'
image: https://www.b-green.io/apple-touch-icon.png
jsonld:
- class_count: 2
  name: B Green Io Context
  property_count: 4
  slug: b-green-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.b-green.io over streamable HTTP; 4 tools listed.
  name: B-Green Ventures MCP Server
  slug: b-green-io
modified: '2026-12-24'
name: B-Green Ventures
nav: Providers
network: true
overview: 'B-Green Ventures publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Ask API, MCP API, and 1 more. Tagged areas include Company, Artificial Intelligence, Venture Builder, Legal Tech, and Human Resources.


  The B-Green Ventures catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  B-Green Ventures'' developer surface includes documentation and 26 more developer resources.'
plans:
- name: B-Green Ventures Plans Pricing
  plan_count: 0
  slug: b-green-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: B-Green Ventures Rate Limits
  slug: b-green-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: B-Green Ventures API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: b-green-io-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.8
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.0
    developer_ergonomics: 11.0
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: B-Green Ventures Authentication
  slug: b-green-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: B-Green Ventures Domain Security
  slug: b-green-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: B-Green Ventures Vulnerability Disclosure
  slug: b-green-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: ask-b-green-website
  slug: b-green-io-ask-website
  url: https://artifacts.apis.io/b-green-io/skills/b-green-io-ask-website.md
slug: b-green-io
tags:
- Company
- Artificial Intelligence
- Venture Builder
- Legal Tech
- Human Resources
- MCP
- NLWeb
- Spain
website: https://b-green.io/
---
