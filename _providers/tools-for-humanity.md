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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Tools For Humanity services.
  name: Tools For Humanity API
  slug: tools-for-humanity-api-2
- description: Tools For Humanity API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Tools For Humanity API
  slug: tools-for-humanity-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/tools-for-humanity/well-known/tools-for-humanity-toolsforhumanity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tools-for-humanity-toolsforhumanity-security.txt
- group: design
  href: https://artifacts.apis.io/tools-for-humanity/rules/tools-for-humanity-rules.yml
  title: ''
  type: Spectral
  url: rules/tools-for-humanity-rules.yml
- group: design
  href: https://artifacts.apis.io/tools-for-humanity/json-ld/tools-for-humanity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tools-for-humanity-context.jsonld
- group: design
  href: https://artifacts.apis.io/tools-for-humanity/vocabulary/tools-for-humanity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tools-for-humanity-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tools-for-humanity/data-model/tools-for-humanity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tools-for-humanity-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/toolsforhumanity
- group: design
  href: https://artifacts.apis.io/tools-for-humanity/conformance/tools-for-humanity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tools-for-humanity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tools-for-humanity/llms/tools-for-humanity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tools-for-humanity-llms.txt
- group: other
  href: https://artifacts.apis.io/tools-for-humanity/a2a/tools-for-humanity-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tools-for-humanity-a2a.yml
- group: auth
  href: https://artifacts.apis.io/tools-for-humanity/well-known/tools-for-humanity-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tools-for-humanity-www-security.txt
- group: auth
  href: https://artifacts.apis.io/tools-for-humanity/well-known/tools-for-humanity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tools-for-humanity-security.txt
- group: auth
  href: https://artifacts.apis.io/tools-for-humanity/well-known/tools-for-humanity-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tools-for-humanity-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/tools-for-humanity/well-known/tools-for-humanity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tools-for-humanity-well-known.yml
- group: other
  href: https://artifacts.apis.io/tools-for-humanity/hosts/tools-for-humanity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tools-for-humanity-hosts.yml
- group: other
  href: https://artifacts.apis.io/tools-for-humanity/vendors/tools-for-humanity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tools-for-humanity-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toolsforhumanity.com/legal/privacy-notice
- group: docs
  title: ''
  type: Documentation
  url: https://docs.toolsforhumanity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/toolsforhumanity
- group: auth
  href: https://artifacts.apis.io/tools-for-humanity/security/tools-for-humanity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tools-for-humanity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tools-for-humanity/security/tools-for-humanity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tools-for-humanity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolsforhumanity.com
coverage:
  checked: '2026-12-18'
  detail: Documentation is served as a JavaScript-rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.toolsforhumanity.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Tools For Humanity is a technology company building for humans in the age of AI. Founded in 2019 by Alex Blania (CEO) and Sam Altman (Chairman), it operates from San Francisco, United States and Munich, Germany. The organization brings together over 500 scientists, engineers, creatives, economists and other optimists to develop AI-era tools and platforms that enhance human capabilities and societal wellbeing.
image: https://www.toolsforhumanity.com/images/meta_general.jpg
json_schemas:
- name: PostV1RpcRequest
  property_count: 21
  slug: tools-for-humanity-post-v1-rpc-request
- name: PostV1RpcResponse
  property_count: 14
  slug: tools-for-humanity-post-v1-rpc-response
jsonld:
- class_count: 2
  name: Tools For Humanity Context
  property_count: 16
  slug: tools-for-humanity-context
layout: provider
modified: '2026-12-17'
name: Tools For Humanity
nav: Providers
network: true
overview: 'Tools For Humanity is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Technology, Humanity, Innovation, and Research.


  The Tools For Humanity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tools For Humanity''s developer surface includes documentation and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Tools For Humanity API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: tools-for-humanity-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 21.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 24.4
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tools For Humanity Domain Security
  slug: tools-for-humanity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tools For Humanity Vulnerability Disclosure
  slug: tools-for-humanity-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: tools-for-humanity
tags:
- Artificial Intelligence
- Technology
- Humanity
- Innovation
- Research
website: https://toolsforhumanity.com
---
