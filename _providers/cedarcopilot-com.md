---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cedar provides an AI‑native workspace with tools for sales teams, documented at the reference page.
  name: Cedar API
  slug: cedar-api
- description: Cedar API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Cedar API
  slug: cedarcopilot-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/cedarcopilot-com/rules/cedarcopilot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cedarcopilot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cedarcopilot-com/vocabulary/cedarcopilot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cedarcopilot-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/cedarcopilot-com/security/cedarcopilot-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cedarcopilot-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/cedarcopilot-com/conformance/cedarcopilot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cedarcopilot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cedarcopilot-com/llms/cedarcopilot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cedarcopilot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cedarcopilot-com/a2a/cedarcopilot-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cedarcopilot-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/cedarcopilot-com/well-known/cedarcopilot-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cedarcopilot-com-security.txt
- group: auth
  href: https://artifacts.apis.io/cedarcopilot-com/well-known/cedarcopilot-com-mail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cedarcopilot-com-mail-security.txt
- group: auth
  href: https://artifacts.apis.io/cedarcopilot-com/well-known/cedarcopilot-com-api-mail-cedarcopilot-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cedarcopilot-com-api-mail-cedarcopilot-com-security.txt
- group: agent
  href: https://artifacts.apis.io/cedarcopilot-com/well-known/cedarcopilot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cedarcopilot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cedarcopilot-com/hosts/cedarcopilot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cedarcopilot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cedarcopilot-com/vendors/cedarcopilot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cedarcopilot-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://cedarcopilot.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cedarcopilot.com/reference/tool-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cedarcopilot.com/getting-started/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cedarcopilot.com/
- group: auth
  href: https://artifacts.apis.io/cedarcopilot-com/security/cedarcopilot-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cedarcopilot-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cedarcopilot-com/security/cedarcopilot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cedarcopilot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cedarcopilot.com/
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite probing documented endpoints.
  evidence:
  - status: 404
    url: https://docs.cedarcopilot.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cedar provides an AI‑native workspace that analyses sales calls, emails and CRM data to generate a winning playbook and context‑aware follow‑up drafts. By surfacing insights and automating outreach, it helps mid‑funnel sales teams keep deals moving and close faster. The platform integrates with common sales tools and offers a modern, data‑driven approach to revenue operations.
image: https://mail.cedarcopilot.com/og.png
layout: provider
modified: '2026-12-13'
name: Cedar
nav: Providers
network: true
overview: 'Cedar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Cedar catalog on APIs.io includes 1 Spectral governance ruleset.


  Cedar''s developer surface includes engineering blog, API reference, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Cedar API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: cedarcopilot-com-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 20.6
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
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cedar Domain Security
  slug: cedarcopilot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Cedar Vulnerability Disclosure
  slug: cedarcopilot-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cedarcopilot-com
tags:
- Company
website: https://cedarcopilot.com/
---
