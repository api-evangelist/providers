---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    operation_distinctiveness: distinct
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
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://agency.yg3.ai
  baseurl_source: declared
  description: YG3 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: YG3 API
  slug: yg3-ai-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/yg3-ai/capabilities/yg3-ai-capability-edges.yml
  title: YG3 Business Capability Map
  type: CapabilityMap
  url: capabilities/yg3-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/yg3-ai/plans/yg3-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yg3-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yg3-ai/rules/yg3-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/yg3-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/yg3-ai/json-ld/yg3-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yg3-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/yg3-ai/vocabulary/yg3-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yg3-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yg3-ai/data-model/yg3-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yg3-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/yg3-ai/changelog/yg3-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yg3-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/yg3-ai/conformance/yg3-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yg3-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yg3-ai/llms/yg3-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yg3-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/yg3-ai/well-known/yg3-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yg3-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/yg3-ai/hosts/yg3-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yg3-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/yg3-ai/vendors/yg3-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yg3-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yg3.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.yg3.ai/help
- group: auth
  title: ''
  type: Security
  url: https://www.yg3.ai/company/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yg3.ai/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.yg3.ai/press
- group: start
  title: ''
  type: Login
  url: https://www.yg3.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.yg3.ai/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.yg3.ai/blog-category/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.yg3.ai/resources/changelog
- group: auth
  href: https://artifacts.apis.io/yg3-ai/security/yg3-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yg3-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yg3.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yg3.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.yg3.ai/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.yg3.ai/contact
coverage:
  checked: '2026-11-29'
  detail: The provider's public documentation pages contain no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.yg3.ai/get-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: YG3 provides AI‑powered marketing tools for local businesses, helping them build websites, run paid ads, manage SEO, and engage customers across platforms. The platform offers content creation, LinkedIn advertising, local search optimization, and a dashboard that connects AI insights to campaign performance. It targets agencies, multi‑location firms, law practices, medical providers, home‑service contractors, gyms, real‑estate agents, and other small‑to‑medium enterprises seeking affordable, automated marketing solutions. YG3 aims to make sophisticated digital marketing accessible without requiring deep technical expertise.
image: https://www.yg3.ai/og.png
json_schemas:
- name: PostApiV1WorkspacesRequest
  property_count: 3
  slug: yg3-ai-post-api-v1-workspaces-request
- name: PostMcpRequest
  property_count: 4
  slug: yg3-ai-post-mcp-request
- name: PostMcpResponse
  property_count: 4
  slug: yg3-ai-post-mcp-response
jsonld:
- class_count: 3
  name: Yg3 Ai Context
  property_count: 9
  slug: yg3-ai-context
layout: provider
modified: '2026-11-28'
name: YG3
nav: Providers
network: true
overview: 'YG3 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Artificial Intelligence, Software-as-a-Service, and Local Business.


  The YG3 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  YG3''s developer surface includes changelog, support, getting-started guide, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: YG3 Plans Pricing
  plan_count: 4
  slug: yg3-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: YG3 API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: yg3-ai-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 37.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YG3 Domain Security
  slug: yg3-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yg3-ai
tags:
- Company
- Marketing
- Artificial Intelligence
- Software-as-a-Service
- Local Business
website: https://yg3.ai/
---
