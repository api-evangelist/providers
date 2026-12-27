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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MaximoFN Agentic Access
  operation_count: 2
  slug: maximofn-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.maximofn.com
  baseurl_source: declared
  description: The Content.json API from MaximoFN — 2 operation(s) for content.json.
  name: MaximoFN Content.json API
  slug: maximofn-com-content-json-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/maximofn-com/agentic-access/maximofn-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maximofn-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/maximofn-com/rules/maximofn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/maximofn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/maximofn-com/json-ld/maximofn-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maximofn-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/maximofn-com/vocabulary/maximofn-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maximofn-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/maximofn-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/maximofn-com/data-model/maximofn-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maximofn-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/maximofn-com/errors/maximofn-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maximofn-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maximofn-com/conformance/maximofn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maximofn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maximofn-com/llms/maximofn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maximofn-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/maximofn-com/well-known/maximofn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maximofn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/maximofn-com/hosts/maximofn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maximofn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maximofn-com/vendors/maximofn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maximofn-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maximofn.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.maximofn.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maximofn
- group: company
  title: ''
  type: Blog
  url: https://www.maximofn.com/blog/
- group: auth
  href: https://artifacts.apis.io/maximofn-com/security/maximofn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maximofn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maximofn.com/
created: '2026-11-18'
description: MaximoFN is a Spanish‑language AI and machine‑learning consultancy and content platform. It offers a public read‑only API that indexes blog posts, projects, tips and datasets, targeting agents, crawlers and developers. The site showcases AI‑driven agents, multi‑agent tutoring systems, and open‑source tools, reflecting extensive experience in LLM integration, LangGraph, and cloud deployment.
image: https://images.maximofn.com/MFN_logo_og.webp
json_schemas:
- name: ContentIndex
  property_count: 12
  slug: maximofn-com-content-index
jsonld:
- class_count: 4
  name: Maximofn Com Context
  property_count: 21
  slug: maximofn-com-context
layout: provider
modified: '2026-11-18'
name: MaximoFN
nav: Providers
network: true
overview: 'MaximoFN publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Content.json API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Consultancy, and Spanish.


  The MaximoFN catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MaximoFN''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: MaximoFN API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: maximofn-com-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 32.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.55
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 8.6
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/maximofn-com/maximofn-com-2026-12-08T230353.png
security:
- kind: domain-security
  name: MaximoFN Domain Security
  slug: maximofn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maximofn-com
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Consultancy
- Spanish
website: https://maximofn.com/
---
