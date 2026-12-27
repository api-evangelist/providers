---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Eshmere Ltd Agentic Access
  operation_count: 36
  slug: eshmere-ai-agentic-access
  summary_line: 36 operations · 25 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mcp.tenda.eshmere.ai
  baseurl_source: declared
  description: 'Winquill drafting bids, and the Library it learns from. Scope: drafting.'
  name: Eshmere Ltd Drafting API
  slug: eshmere-ai-drafting-api
- baseURL: https://mcp.tenda.eshmere.ai
  baseurl_source: declared
  description: 'The team''s pipeline, watches, the company profile and alerts. Scope: pipeline.'
  name: Eshmere Ltd Pipeline API
  slug: eshmere-ai-pipeline-api
- baseURL: https://mcp.tenda.eshmere.ai
  baseurl_source: declared
  description: 'Tools that change nothing. Scope: read.'
  name: Eshmere Ltd Read API
  slug: eshmere-ai-read-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/eshmere-ai/capabilities/eshmere-ai-capability-edges.yml
  title: Eshmere Ltd Business Capability Map
  type: CapabilityMap
  url: capabilities/eshmere-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eshmere-ai/agentic-access/eshmere-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eshmere-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eshmere-ai/rules/eshmere-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/eshmere-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/eshmere-ai/json-ld/eshmere-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eshmere-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/eshmere-ai/vocabulary/eshmere-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eshmere-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eshmere-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eshmere-ai/data-model/eshmere-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eshmere-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/eshmere-ai/errors/eshmere-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eshmere-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eshmere-ai/conformance/eshmere-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eshmere-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eshmere-ai/llms/eshmere-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eshmere-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/eshmere-ai/a2a/eshmere-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/eshmere-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/eshmere-ai/well-known/eshmere-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eshmere-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/eshmere-ai/hosts/eshmere-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eshmere-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/eshmere-ai/vendors/eshmere-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eshmere-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eshmere-ai/authentication/eshmere-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eshmere-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eshmere-ai/security/eshmere-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eshmere-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eshmere.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eshmere.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://winquill.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:hello@eshmere.ai?subject=API
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eshmere.ai/legal#privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eshmere.ai/legal#terms
created: '2026-11-07'
description: Eshmere Ltd provides AI-driven tools for public procurement and rental property management. Their flagship products include Winquill, an AI assistant that helps public agencies navigate tenders across 30 countries, and Letwarden, which assists landlords in England with tenant screening and lease management. The company leverages advanced language models to automate document analysis, risk assessment, and decision support, aiming to increase efficiency and transparency in public sector contracting and private rental markets.
image: https://www.eshmere.ai/brand/eshmere-og.png
jsonld:
- class_count: 1
  name: Eshmere Ai Context
  property_count: 2
  slug: eshmere-ai-context
layout: provider
modified: '2026-11-07'
name: Eshmere Ltd
nav: Providers
network: true
overview: 'Eshmere Ltd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Drafting API, Pipeline API, and Read API. Tagged areas include Artificial Intelligence, Public Procurement, Real Estate, Automation, and Software-as-a-Service.


  The Eshmere Ltd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eshmere Ltd''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Eshmere Ltd API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: eshmere-ai-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 35.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.62
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Eshmere Ltd Authentication
  slug: eshmere-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eshmere Ltd Domain Security
  slug: eshmere-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: eshmere-ai-add-tender-to-pipeline
  slug: eshmere-ai-add-tender-to-pipeline
  url: https://artifacts.apis.io/eshmere-ai/skills/eshmere-ai-add-tender-to-pipeline.md
- name: eshmere-ai-draft-bid
  slug: eshmere-ai-draft-bid
  url: https://artifacts.apis.io/eshmere-ai/skills/eshmere-ai-draft-bid.md
- name: eshmere-ai-read-tender
  slug: eshmere-ai-read-tender
  url: https://artifacts.apis.io/eshmere-ai/skills/eshmere-ai-read-tender.md
slug: eshmere-ai
tags:
- Artificial Intelligence
- Public Procurement
- Real Estate
- Automation
- Software-as-a-Service
website: https://www.eshmere.ai/
---
