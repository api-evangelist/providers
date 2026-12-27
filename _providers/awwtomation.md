---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Awwtomation MCP platform as documented at the developer docs.
  name: Awwtomation API
  slug: awwtomation-api-2
- baseURL: https://backend.aisensy.com
  baseurl_source: declared
  description: Awwtomation API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Awwtomation API
  slug: awwtomation-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/awwtomation/plans/awwtomation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awwtomation-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/awwtomation/rules/awwtomation-rules.yml
  title: ''
  type: Spectral
  url: rules/awwtomation-rules.yml
- group: design
  href: https://artifacts.apis.io/awwtomation/json-ld/awwtomation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awwtomation-context.jsonld
- group: design
  href: https://artifacts.apis.io/awwtomation/vocabulary/awwtomation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awwtomation-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/awwtomation/data-model/awwtomation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awwtomation-data-model.yml
- group: auth
  href: https://artifacts.apis.io/awwtomation/authentication/awwtomation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awwtomation-authentication.yml
- group: design
  href: https://artifacts.apis.io/awwtomation/conformance/awwtomation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awwtomation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awwtomation/llms/awwtomation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awwtomation-llms.txt
- group: agent
  href: https://artifacts.apis.io/awwtomation/well-known/awwtomation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awwtomation-well-known.yml
- group: other
  href: https://artifacts.apis.io/awwtomation/hosts/awwtomation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awwtomation-hosts.yml
- group: other
  href: https://artifacts.apis.io/awwtomation/vendors/awwtomation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awwtomation-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awwtomation.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awwtomation.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://awwtomation.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.awwtomation.com/login
- group: company
  title: ''
  type: Blog
  url: https://awwtomation.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.awwtomation.com/docs/get-started/quickstart/
- group: auth
  href: https://artifacts.apis.io/awwtomation/security/awwtomation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awwtomation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awwtomation.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.awwtomation.com/docs/
coverage:
  checked: '2026-12-14'
  detail: Documentation site renders via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.awwtomation.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Awwtomation provides a hosted MCP (Multi-Channel Platform) that connects over 400 business tools to AI models like Claude, ChatGPT, and Codex. Users can compare stores, monitor ad spend, and start for free with two connections. The platform offers seasonal promotions, such as a 27% discount on yearly plans, and includes a comprehensive documentation site at docs.awwtomation.com. It aims to simplify integration of AI services into existing workflows, supporting a wide range of SaaS applications.
image: https://awwtomation.com/awwtomation-mcp.png
json_schemas:
- name: PostCampaignT1ApiV2Request
  property_count: 3
  slug: awwtomation-post-campaign-t1-api-v2-request
jsonld:
- class_count: 1
  name: Awwtomation Context
  property_count: 3
  slug: awwtomation-context
layout: provider
modified: '2026-12-14'
name: Awwtomation
nav: Providers
network: true
overview: 'Awwtomation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Integration, Automation, and MCP.


  The Awwtomation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Awwtomation''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Awwtomation Plans Pricing
  plan_count: 5
  slug: awwtomation-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Awwtomation API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: awwtomation-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 33.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.3
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Awwtomation Authentication
  slug: awwtomation-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Awwtomation Domain Security
  slug: awwtomation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: awwtomation
tags:
- Company
- Artificial Intelligence
- Integration
- Automation
- MCP
website: https://awwtomation.com
---
