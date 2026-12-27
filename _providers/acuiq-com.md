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
    agent_card: conformant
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: AcuiQ Agentic Access
  operation_count: 9
  slug: acuiq-com-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Checkout API from AcuiQ — 1 operation(s) for checkout.
  name: AcuiQ Checkout API
  slug: acuiq-com-checkout-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Corpus API from AcuiQ — 1 operation(s) for corpus.
  name: AcuiQ Corpus API
  slug: acuiq-com-corpus-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Llms.txt API from AcuiQ — 1 operation(s) for llms.txt.
  name: AcuiQ Llms.txt API
  slug: acuiq-com-llms-txt-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Mcp API from AcuiQ — 1 operation(s) for mcp.
  name: AcuiQ MCP API
  slug: acuiq-com-mcp-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Meridians API from AcuiQ — 1 operation(s) for meridians.
  name: AcuiQ Meridians API
  slug: acuiq-com-meridians-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Protocols API from AcuiQ — 1 operation(s) for protocols.
  name: AcuiQ Protocols API
  slug: acuiq-com-protocols-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Reviews API from AcuiQ — 1 operation(s) for reviews.
  name: AcuiQ Reviews API
  slug: acuiq-com-reviews-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Symptoms API from AcuiQ — 1 operation(s) for symptoms.
  name: AcuiQ Symptoms API
  slug: acuiq-com-symptoms-api
- baseURL: https://acuiq.com
  baseurl_source: declared
  description: The Wiki API from AcuiQ — 1 operation(s) for wiki.
  name: AcuiQ Wiki API
  slug: acuiq-com-wiki-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/acuiq-com/capabilities/acuiq-com-capability-edges.yml
  title: AcuiQ Business Capability Map
  type: CapabilityMap
  url: capabilities/acuiq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acuiq-com/agentic-access/acuiq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acuiq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/acuiq-com/rules/acuiq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/acuiq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/acuiq-com/json-ld/acuiq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acuiq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/acuiq-com/vocabulary/acuiq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acuiq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acuiq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acuiq-com/data-model/acuiq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acuiq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/acuiq-com/errors/acuiq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acuiq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acuiq-com/conformance/acuiq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acuiq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acuiq-com/llms/acuiq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acuiq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/acuiq-com/a2a/acuiq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/acuiq-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/acuiq-com/mcp/acuiq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acuiq-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/acuiq-com/hosts/acuiq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acuiq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/acuiq-com/vendors/acuiq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acuiq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/acuiq-com/authentication/acuiq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acuiq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acuiq-com/security/acuiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acuiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acuiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://acuiq.com/wiki
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acuiq.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acuiq.com/terms
- group: operate
  title: ''
  type: FAQ
  url: https://acuiq.com/faq
- group: commercial
  href: https://artifacts.apis.io/acuiq-com/terms/acuiq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acuiq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acuiq-com/privacy/acuiq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acuiq-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/acuiq-com/ai-preferences/acuiq-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acuiq-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acuiq-com/data-license/acuiq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acuiq-com-data-license.yml
created: '2026-10-31'
description: AcuiQ provides a searchable index of acupuncture points linked to published scientific studies and clinical texts. Users can enter symptoms to retrieve point selections with source citations, without needing to create an account or share personal data. The platform also offers related guides, needle products, and reference charts for clinicians and students, emphasizing transparency and evidence-based information.
image: https://acuiq.com/opengraph-image?425f19851a3e450d
json_schemas:
- name: CorpusLine
  property_count: 15
  slug: acuiq-com-corpus-line
- name: MeridianListResponse
  property_count: 3
  slug: acuiq-com-meridian-list-response
- name: SearchResultResponse
  property_count: 3
  slug: acuiq-com-search-result-response
- name: SymptomListResponse
  property_count: 3
  slug: acuiq-com-symptom-list-response
- name: WikiSearchResponse
  property_count: 8
  slug: acuiq-com-wiki-search-response
jsonld:
- class_count: 15
  name: Acuiq Com Context
  property_count: 57
  slug: acuiq-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at acuiq.com.
  name: AcuiQ MCP Server
  slug: acuiq-com-mcp-yml
modified: '2026-10-31'
name: AcuiQ
nav: Providers
network: true
overview: 'AcuiQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Checkout API, Corpus API, Llms.txt API, and 6 more. Tagged areas include Health, Acupuncture, Data, Research, and Wellness.


  The AcuiQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AcuiQ''s developer surface includes authentication, documentation, FAQ, and 22 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: AcuiQ API Rules
  rule_count: 13
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 0
  slug: acuiq-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.19
  coverage:
    artifact_dirs: 27
    catalog_earned: 58.4
    catalog_earned_first_party: 0.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 19.7
    contract_quality: 68.2
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/acuiq-com/acuiq-com-2026-12-08T090938.png
security:
- kind: authentication
  name: AcuiQ Authentication
  slug: acuiq-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AcuiQ Domain Security
  slug: acuiq-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: acuiq-com
tags:
- Health
- Acupuncture
- Data
- Research
- Wellness
website: https://acuiq.com/
---
