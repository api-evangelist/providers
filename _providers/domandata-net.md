---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: API for Domandata survey platform
  name: Domandata API
  slug: domandata-api
- description: 'Domandata API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-05); not the provider''s own document.'
  name: Domandata API
  slug: domandata-net-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/domandata-net/finops/domandata-net-finops.yml
  title: ''
  type: FinOps
  url: finops/domandata-net-finops.yml
- group: agent
  href: https://artifacts.apis.io/domandata-net/mcp/domandata-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/domandata-net-mcp.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.domandata.net/guides
- group: commercial
  href: https://artifacts.apis.io/domandata-net/plans/domandata-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domandata-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/rules/domandata-net-rules.yml
  title: ''
  type: Spectral
  url: rules/domandata-net-rules.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/json-ld/domandata-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/domandata-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/domandata-net/vocabulary/domandata-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/domandata-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/data-model/domandata-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domandata-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/domandata-net/changelog/domandata-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/domandata-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/conventions/domandata-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domandata-net-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.domandata.net/trust
- group: auth
  href: https://artifacts.apis.io/domandata-net/authentication/domandata-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domandata-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/conformance/domandata-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domandata-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/domandata-net/llms/domandata-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domandata-net-llms.txt
- group: other
  href: https://artifacts.apis.io/domandata-net/hosts/domandata-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/domandata-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/domandata-net/vendors/domandata-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/domandata-net-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.domandata.net/status
- group: auth
  title: ''
  type: Security
  url: https://www.domandata.net/security
- group: start
  title: ''
  type: Login
  url: https://www.domandata.net/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.domandata.net/changelog
- group: auth
  href: https://artifacts.apis.io/domandata-net/security/domandata-net-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/domandata-net-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/domandata-net/security/domandata-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/domandata-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/domandata-net/security/domandata-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domandata-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.domandata.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.domandata.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.domandata.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.domandata.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.domandata.net/help
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.domandata.net/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-05'
description: Domandata provides academic survey software for social science research and experiments. It offers visual branching, random assignment, quotas, and analysis‑ready exports, enabling researchers to design complex surveys, manage participant allocation, and obtain clean data for rigorous analysis. The platform supports customizable logic, secure data handling, and integrates with statistical tools, making it suitable for universities, labs, and research institutes seeking robust experimental survey capabilities.
finops:
- has_sources: true
  method: derived
  name: Domandata Finops
  primary_unit: seat
  service_category: ''
  slug: domandata-net-finops
  template: false
image: https://www.domandata.net/opengraph-image?3aa6850c66b27afc
json_schemas:
- name: GetApiV1ResponsesResponse
  property_count: 2
  slug: domandata-net-get-api-v1-responses-response
jsonld:
- class_count: 1
  name: Domandata Net Context
  property_count: 2
  slug: domandata-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.domandata.net.
  name: Domandata MCP Server
  slug: domandata-mcp-server
modified: '2026-11-05'
name: Domandata
nav: Providers
network: true
overview: 'Domandata is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Surveys, Academic, Research, and Software.


  The Domandata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Domandata''s developer surface includes documentation, changelog, authentication, pricing, support, and 23 more developer resources.'
plans:
- name: Domandata Plans Pricing
  plan_count: 1
  slug: domandata-net-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Domandata API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: domandata-net-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 18.4
      score: 35.3
      weight: 0.15
    base: 40.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.06
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.2
    catalog_earned_first_party: 8.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.4
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 26.2
    discoverability: 66.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Domandata Authentication
  slug: domandata-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Domandata Domain Security
  slug: domandata-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Domandata Vulnerability Disclosure
  slug: domandata-net-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Domandata Trust Center
  slug: domandata-net-trust-center
  summary_line: SOC 2
slug: domandata-net
tags:
- Company
- Surveys
- Academic
- Research
- Software
website: https://www.domandata.net/
---
