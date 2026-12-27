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
    agent_card: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Genomic Intelligence Agentic Access
  operation_count: 12
  slug: genomicintelligence-ai-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 1
apis:
- description: REST API for DNA sequence analysis with transformer language models, offering tasks like promoter, splice, enhancer, chromatin, annotation, and expression prediction.
  name: Genomic Intelligence API
  slug: genomic-intelligence-api
- baseURL: https://api.genomicintelligence.ai
  baseurl_source: declared
  description: Liveness probe and service banner. Public.
  name: Genomic Intelligence Health API
  slug: genomicintelligence-ai-health-api
- baseURL: https://api.genomicintelligence.ai
  baseurl_source: declared
  description: Per-task inference endpoints (sync and async), the model catalogue, and job lifecycle.
  name: Genomic Intelligence Tasks API
  slug: genomicintelligence-ai-tasks-api
- baseURL: https://api.genomicintelligence.ai
  baseurl_source: declared
  description: Multi-stage pipelines that chain two or more task models into one call.
  name: Genomic Intelligence Workflows API
  slug: genomicintelligence-ai-workflows-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/genomicintelligence-ai/capabilities/genomicintelligence-ai-capability-edges.yml
  title: Genomic Intelligence Business Capability Map
  type: CapabilityMap
  url: capabilities/genomicintelligence-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/genomicintelligence-ai/agentic-access/genomicintelligence-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genomicintelligence-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/genomicintelligence-ai/rules/genomicintelligence-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/genomicintelligence-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/genomicintelligence-ai/json-ld/genomicintelligence-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genomicintelligence-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/genomicintelligence-ai/vocabulary/genomicintelligence-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genomicintelligence-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/genomicintelligence-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genomicintelligence-ai/data-model/genomicintelligence-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genomicintelligence-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/genomicintelligence-ai/errors/genomicintelligence-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genomicintelligence-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genomicintelligence-ai/conformance/genomicintelligence-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genomicintelligence-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genomicintelligence-ai/llms/genomicintelligence-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genomicintelligence-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/genomicintelligence-ai/hosts/genomicintelligence-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genomicintelligence-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/genomicintelligence-ai/vendors/genomicintelligence-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genomicintelligence-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.genomicintelligence.ai`
- group: auth
  href: https://artifacts.apis.io/genomicintelligence-ai/authentication/genomicintelligence-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genomicintelligence-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/genomicintelligence-ai/security/genomicintelligence-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genomicintelligence-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genomicintelligence.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genomicintelligence.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api.genomicintelligence.ai/redoc
- group: company
  title: ''
  type: Blog
  url: https://genomicintelligence.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genomicintelligence.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genomicintelligence.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://genomicintelligence.ai/contact
created: '2026-11-09'
description: Genomic Intelligence builds genome-scale AI to predict disease risk, explain heritability, and design actionable genomic edits. The platform offers DNA analysis tools powered by transformer language models, enabling researchers to assess genetic variants, understand heritable traits, and explore therapeutic genome editing possibilities.
image: https://genomicintelligence.ai/GI_logo.png
jsonld:
- class_count: 69
  name: Genomicintelligence Ai Context
  property_count: 111
  slug: genomicintelligence-ai-context
layout: provider
modified: '2026-11-09'
name: Genomic Intelligence
nav: Providers
network: true
overview: 'Genomic Intelligence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Tasks API, Workflows API, and 1 more. Tagged areas include Company, Genomics, Artificial Intelligence, Bioinformatics, and DNA.


  The Genomic Intelligence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Genomic Intelligence''s developer surface includes authentication, documentation, API reference, engineering blog, and 18 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Genomic Intelligence API Rules
  rule_count: 74
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 8
  slug: genomicintelligence-ai-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genomicintelligence-ai/genomicintelligence-ai-2026-12-08T211707.png
security:
- kind: authentication
  name: Genomic Intelligence Authentication
  slug: genomicintelligence-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Genomic Intelligence Domain Security
  slug: genomicintelligence-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: genomicintelligence-ai-predict-promoter
  slug: genomicintelligence-ai-predict-promoter
  url: https://artifacts.apis.io/genomicintelligence-ai/skills/genomicintelligence-ai-predict-promoter.md
slug: genomicintelligence-ai
tags:
- Company
- Genomics
- Artificial Intelligence
- Bioinformatics
- DNA
website: https://genomicintelligence.ai/
---
