---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Cure Cancer With AI Agentic Access
  operation_count: 18
  slug: curecancerwithai-com-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 2
apis:
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: Editorial blog articles.
  name: Cure Cancer With AI Blog API
  slug: curecancerwithai-com-blog-api
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: Clinical trials from public registries.
  name: Cure Cancer With AI Clinical Trials API
  slug: curecancerwithai-com-clinical-trials-api
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: FDA-approved oncology drugs.
  name: Cure Cancer With AI FDA Approvals API
  slug: curecancerwithai-com-fda-approvals-api
- baseURL: https://mammal.curecancerwithai.com
  baseurl_source: declared
  description: Model inference endpoints (require an API key).
  name: Cure Cancer With AI Inference API
  slug: curecancerwithai-com-inference-api
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: IBM MAMMAL biomedical foundation-model predictions.
  name: Cure Cancer With AI MAMMAL API
  slug: curecancerwithai-com-mammal-api
- baseURL: https://mammal.curecancerwithai.com
  baseurl_source: declared
  conformant_ops: 1
  description: Service metadata and documentation (no key required).
  name: Cure Cancer With AI Meta API
  slug: curecancerwithai-com-meta-api
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: Curated cancer news articles.
  name: Cure Cancer With AI News API
  slug: curecancerwithai-com-news-api
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: Pharmaceutical-compound search by characteristics or example drugs (via Moore Metrics).
  name: Cure Cancer With AI Pharma API
  slug: curecancerwithai-com-pharma-api
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: Peer-reviewed oncology research papers from PubMed.
  name: Cure Cancer With AI Research API
  slug: curecancerwithai-com-research-api
- baseURL: https://www.curecancerwithai.com
  baseurl_source: declared
  description: Cross-dataset keyword search.
  name: Cure Cancer With AI Search API
  slug: curecancerwithai-com-search-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/curecancerwithai-com/capabilities/curecancerwithai-com-capability-edges.yml
  title: Cure Cancer With AI Business Capability Map
  type: CapabilityMap
  url: capabilities/curecancerwithai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/curecancerwithai-com/agentic-access/curecancerwithai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/curecancerwithai-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/curecancerwithai-com/rate-limits/curecancerwithai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/curecancerwithai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/curecancerwithai-com/plans/curecancerwithai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curecancerwithai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/rules/curecancerwithai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/curecancerwithai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/json-ld/curecancerwithai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/curecancerwithai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/vocabulary/curecancerwithai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/curecancerwithai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/curecancerwithai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/data-model/curecancerwithai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/curecancerwithai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/conventions/curecancerwithai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curecancerwithai-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/curecancerwithai-com/lifecycle/curecancerwithai-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/curecancerwithai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/lifecycle/curecancerwithai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curecancerwithai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/errors/curecancerwithai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curecancerwithai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curecancerwithai-com/conformance/curecancerwithai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curecancerwithai-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/curecancerwithai-com/overlays/curecancerwithai-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/curecancerwithai-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/curecancerwithai-com/llms/curecancerwithai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curecancerwithai-com-llms.txt
- group: build
  href: https://artifacts.apis.io/curecancerwithai-com/mcp/curecancerwithai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/curecancerwithai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/curecancerwithai-com/mcp/curecancerwithai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/curecancerwithai-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/curecancerwithai-com/hosts/curecancerwithai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curecancerwithai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/curecancerwithai-com/integrations/curecancerwithai-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/curecancerwithai-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/curecancerwithai-com/authentication/curecancerwithai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curecancerwithai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/curecancerwithai-com/security/curecancerwithai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curecancerwithai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.curecancerwithai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.curecancerwithai.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.curecancerwithai.com/ai-api-instructions.md
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.curecancerwithai.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.curecancerwithai.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.curecancerwithai.com/news
- group: company
  title: ''
  type: About
  url: https://www.curecancerwithai.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.curecancerwithai.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.curecancerwithai.com/plans
- group: start
  title: ''
  type: Login
  url: https://www.curecancerwithai.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curecancerwithai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curecancerwithai.com/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/CurecancerwAi
- group: commercial
  href: https://artifacts.apis.io/curecancerwithai-com/terms/curecancerwithai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curecancerwithai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curecancerwithai-com/privacy/curecancerwithai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curecancerwithai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curecancerwithai-com/eligibility/curecancerwithai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curecancerwithai-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/curecancerwithai-com/data-license/curecancerwithai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curecancerwithai-com-data-license.yml
created: '2026-11-04'
description: Cure Cancer With AI (curecancerwithai.com) is a Chicago-based cancer information platform founded by Hiram Farrer that scans and analyzes news articles, research papers, FDA approvals and clinical trials across cancer types for patients and caregivers. It publishes a free public REST API (OpenAPI 3.1) for oncology research papers, news, blog posts, FDA approvals and clinical trials, IBM MAMMAL biomedical model predictions, an MCP server, and llms.txt instructions for AI agents.
image: https://aicloud.b-cdn.net/ccwai/robotccwai.jpg
json_schemas:
- name: BlogPost
  property_count: 9
  slug: curecancerwithai-com-blog-post
- name: ClinToxRequest
  property_count: 1
  slug: curecancerwithai-com-clin-tox-request
- name: ClinToxResponse
  property_count: 2
  slug: curecancerwithai-com-clin-tox-response
- name: ClinicalTrial
  property_count: 12
  slug: curecancerwithai-com-clinical-trial
- name: CompoundSearchRequest
  property_count: 3
  slug: curecancerwithai-com-compound-search-request
- name: DtiRequest
  property_count: 4
  slug: curecancerwithai-com-dti-request
- name: DTIRequest
  property_count: 4
  slug: curecancerwithai-com-dtirequest
- name: DTIResponse
  property_count: 1
  slug: curecancerwithai-com-dtiresponse
- name: FdaApproval
  property_count: 10
  slug: curecancerwithai-com-fda-approval
- name: HealthResponse
  property_count: 3
  slug: curecancerwithai-com-health-response
- name: MassSearchResult
  property_count: 2
  slug: curecancerwithai-com-mass-search-result
- name: NewsItem
  property_count: 8
  slug: curecancerwithai-com-news-item
- name: PaginatedResponse
  property_count: 2
  slug: curecancerwithai-com-paginated-response
- name: PPIRequest
  property_count: 2
  slug: curecancerwithai-com-ppirequest
- name: PPIResponse
  property_count: 1
  slug: curecancerwithai-com-ppiresponse
- name: ResearchPaper
  property_count: 12
  slug: curecancerwithai-com-research-paper
jsonld:
- class_count: 18
  name: Curecancerwithai Com Context
  property_count: 66
  slug: curecancerwithai-com-context
layout: provider
mcp_servers:
- description: Remote Model Context Protocol server (Streamable HTTP) published by Cure Cancer With AI, exposing its public oncology data API and IBM MAMMAL prediction endpoints as tools.
  name: Cure Cancer With AI MCP Server
  slug: cure-cancer-with-ai-mcp-server
modified: '2026-11-04'
name: Cure Cancer With AI
nav: Providers
network: true
overview: 'Cure Cancer With AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Blog API, Clinical Trials API, FDA Approvals API, and 7 more. Tagged areas include Company, Cancer, Oncology, Healthcare, and Clinical Trials.


  The Cure Cancer With AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cure Cancer With AI''s developer surface includes authentication, documentation, engineering blog, support, pricing, and 34 more developer resources.'
plans:
- name: Cure Cancer With AI Plans Pricing
  plan_count: 2
  slug: curecancerwithai-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Cure Cancer With AI Rate Limits
  slug: curecancerwithai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Cure Cancer With AI API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: curecancerwithai-com-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.56
  coverage:
    artifact_dirs: 34
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 39.0
    discoverability: 76.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cure Cancer With AI Authentication
  slug: curecancerwithai-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cure Cancer With AI Domain Security
  slug: curecancerwithai-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: find-clinical-trials
  slug: curecancerwithai-com-find-clinical-trials
  url: https://artifacts.apis.io/curecancerwithai-com/skills/curecancerwithai-com-find-clinical-trials.md
- name: research-a-cancer-topic
  slug: curecancerwithai-com-research-a-cancer-topic
  url: https://artifacts.apis.io/curecancerwithai-com/skills/curecancerwithai-com-research-a-cancer-topic.md
- name: screen-a-drug-candidate
  slug: curecancerwithai-com-screen-a-drug-candidate
  url: https://artifacts.apis.io/curecancerwithai-com/skills/curecancerwithai-com-screen-a-drug-candidate.md
slug: curecancerwithai-com
tags:
- Company
- Cancer
- Oncology
- Healthcare
- Clinical Trials
- Biomedical AI
- Medical Research
- MCP
website: https://www.curecancerwithai.com/
---
