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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for Nexsus AI workspace platform.
  name: Nexsus API
  slug: nexsus-api
- baseURL: https://app.nexsus.com.au
  baseurl_source: declared
  description: 'Nexsus API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nexsus API
  slug: nexsus-com-au-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/nexsus-com-au/plans/nexsus-com-au-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexsus-com-au-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexsus-com-au/rules/nexsus-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/nexsus-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/nexsus-com-au/json-ld/nexsus-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexsus-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexsus-com-au/vocabulary/nexsus-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexsus-com-au-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nexsus-com-au/data-model/nexsus-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexsus-com-au-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.nexsus.com.au/security.html
- group: design
  href: https://artifacts.apis.io/nexsus-com-au/conformance/nexsus-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexsus-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexsus-com-au/llms/nexsus-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexsus-com-au-llms.txt
- group: auth
  href: https://artifacts.apis.io/nexsus-com-au/well-known/nexsus-com-au-uat-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexsus-com-au-uat-www-security.txt
- group: auth
  href: https://artifacts.apis.io/nexsus-com-au/well-known/nexsus-com-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexsus-com-au-security.txt
- group: auth
  href: https://artifacts.apis.io/nexsus-com-au/well-known/nexsus-com-au-nexsus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexsus-com-au-nexsus-security.txt
- group: agent
  href: https://artifacts.apis.io/nexsus-com-au/well-known/nexsus-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexsus-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexsus-com-au/hosts/nexsus-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexsus-com-au-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexsus.com.au/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexsus.com.au/privacy.html
- group: start
  title: ''
  type: Login
  url: https://dash.nexsus.com.au/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.nexsus.com.au/docs/reference/grammar.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nexsus.com.au/docs/nexsus-getting-started/1a-what-is-nexsus-a-simple-overview.html
- group: auth
  href: https://artifacts.apis.io/nexsus-com-au/security/nexsus-com-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexsus-com-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexsus-com-au/security/nexsus-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexsus-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexsus.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nexsus.com.au/docs/index.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nexsus.com.au/pricing.html
- group: company
  title: ''
  type: About
  url: https://www.nexsus.com.au/about.html
- group: operate
  title: ''
  type: Support
  url: https://www.nexsus.com.au/about.html
- group: company
  title: ''
  type: Blog
  url: https://www.nexsus.com.au/videos.html
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are static HTML without OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files.
  evidence:
  - status: 200
    url: https://www.nexsus.com.au/docs/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nexsus provides a private workspace for AI assistants, offering persistent, structured memory that is auditable and secure. Built by an accountant team, it ensures data integrity and reliability, supporting multiple AI tools like Claude and ChatGPT. The platform includes a dashboard for managing records, pricing in Australian dollars, and comprehensive documentation for developers.
image: https://www.nexsus.com.au/og-image.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: nexsus-com-au-post-mcp-request
jsonld:
- class_count: 1
  name: Nexsus Com Au Context
  property_count: 4
  slug: nexsus-com-au-context
layout: provider
modified: '2026-11-19'
name: Nexsus
nav: Providers
network: true
overview: 'Nexsus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Workspace, and Auditable.


  The Nexsus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nexsus'' developer surface includes API reference, getting-started guide, documentation, pricing, support, engineering blog, and 20 more developer resources.'
plans:
- name: Nexsus Plans Pricing
  plan_count: 5
  slug: nexsus-com-au-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Nexsus API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: nexsus-com-au-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 36.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nexsus Domain Security
  slug: nexsus-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nexsus Vulnerability Disclosure
  slug: nexsus-com-au-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nexsus-com-au
tags:
- Company
- Artificial Intelligence
- Memory
- Workspace
- Auditable
website: https://www.nexsus.com.au/
---
