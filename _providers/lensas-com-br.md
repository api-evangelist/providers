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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: LensAs Agentic Access
  operation_count: 5
  slug: lensas-com-br-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://lensas.com.br/optical-api
  baseurl_source: declared
  description: The Calculate Decentration API from LensAs — 1 operation(s) for calculate decentration.
  name: LensAs Calculate Decentration API
  slug: lensas-com-br-calculate-decentration-api
- baseURL: https://lensas.com.br/optical-api
  baseurl_source: declared
  description: The Calculate Prism API from LensAs — 1 operation(s) for calculate prism.
  name: LensAs Calculate Prism API
  slug: lensas-com-br-calculate-prism-api
- baseURL: https://lensas.com.br/optical-api
  baseurl_source: declared
  description: The Get Optical Topic API from LensAs — 1 operation(s) for get optical topic.
  name: LensAs Get Optical Topic API
  slug: lensas-com-br-get-optical-topic-api
- baseURL: https://lensas.com.br/optical-api
  baseurl_source: declared
  description: The Search Optical Knowledge API from LensAs — 1 operation(s) for search optical knowledge.
  name: LensAs Search Optical Knowledge API
  slug: lensas-com-br-search-optical-knowledge-api
- baseURL: https://lensas.com.br/optical-api
  baseurl_source: declared
  description: The Transpose Prescription API from LensAs — 1 operation(s) for transpose prescription.
  name: LensAs Transpose Prescription API
  slug: lensas-com-br-transpose-prescription-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/lensas-com-br/agentic-access/lensas-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lensas-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lensas-com-br/rules/lensas-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/lensas-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/lensas-com-br/errors/lensas-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lensas-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lensas-com-br/conformance/lensas-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lensas-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lensas-com-br/llms/lensas-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lensas-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/lensas-com-br/hosts/lensas-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lensas-com-br-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lensas.com.br/privacidade/
- group: auth
  href: https://artifacts.apis.io/lensas-com-br/security/lensas-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lensas-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lensas.com.br/
created: '2026-11-15'
description: LensAs provides a comprehensive ecosystem for optical stores, integrating sales, inventory, finance, and fiscal tools with AI-driven analytics. The platform connects management, Iris analytics, and optical prescription tools, enabling remote frame capture, DNP imaging, and streamlined lab communication. It supports multilingual interfaces and offers customizable plans for individual shops, networks, and laboratories, aiming to digitize and optimize the entire optical retail workflow.
layout: provider
modified: '2026-11-15'
name: LensAs
nav: Providers
network: true
overview: 'LensAs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Calculate Decentration API, Calculate Prism API, Get Optical Topic API, and 2 more. Tagged areas include Optical, Software-as-a-Service, Artificial Intelligence, Retail, and Healthcare.


  The LensAs catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: LensAs API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: lensas-com-br-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 12.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.08
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lensas-com-br/lensas-com-br-2026-12-08T224408.png
security:
- kind: domain-security
  name: LensAs Domain Security
  slug: lensas-com-br-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lensas-com-br
tags:
- Optical
- Software-as-a-Service
- Artificial Intelligence
- Retail
- Healthcare
website: https://lensas.com.br/
---
