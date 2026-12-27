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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 85
  human_in_the_loop: 1
  name: BurstIQ Agentic Access
  operation_count: 171
  slug: burstiq-agentic-access
  summary_line: 171 operations · 85 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Set of operations for Blast AI
  name: BurstIQ BlastAI APIs API
  slug: burstiq-blastai-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Manages all customers and their Secure Data Zones
  name: BurstIQ Customer Directory APIs API
  slug: burstiq-customer-directory-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Data Pipelines are managed for use of manipulating data
  name: BurstIQ Data Pipeline APIs API
  slug: burstiq-data-pipeline-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Field Mapping Step is a step used in Data Pipelines and is used to map fields
  name: BurstIQ Data Pipeline Field Mapping Step APIs API
  slug: burstiq-data-pipeline-field-mapping-step-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: JS Transform Step is a step used in Data Pipelines and is used to transform fields
  name: BurstIQ Data Pipeline JS Transform Step APIs API
  slug: burstiq-data-pipeline-js-transform-step-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: DataPipeline Rule are created individually then later added to rule sets
  name: BurstIQ Data Pipeline Rule APIs API
  slug: burstiq-data-pipeline-rule-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: RuleSet Step is a step used in Data Pipelines and is used to execute a series of rules
  name: BurstIQ Data Pipeline RuleSet Step APIs API
  slug: burstiq-data-pipeline-ruleset-step-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: DbSchema is an alternative method to define the dictionaries of the SDZ; it is a 3rd party tool https://dbschema.com/
  name: BurstIQ DbSchema APIs API
  slug: burstiq-dbschema-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Dictionaries are schemas essentially, they describe the data allowed within a Node of a LifeGraph (can be thought of as a record too); a Node in the LG is akin to a Smart Data Object
  name: BurstIQ Dictionary Metadata APIs API
  slug: burstiq-dictionary-metadata-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Edge Definitions are required for the system to know what edges are allowed between live node data
  name: BurstIQ Edge Definition Metadata APIs API
  slug: burstiq-edge-definition-metadata-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Glossary items hold no actual function in the secure data zone, merely a method for defining the business terms, usage, interactions, etc of the data within the SDZ
  name: BurstIQ Glossary Metadata APIs API
  slug: burstiq-glossary-metadata-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: In basic terms, these endpoints are the CRUD+T operations for transactional data on the platform
  name: BurstIQ Graph Chain APIs API
  slug: burstiq-graph-chain-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Platform support asynchronous jobs, and these endpoints allow for the creation, status, and management of these jobs
  name: BurstIQ Job Manager APIs API
  slug: burstiq-job-manager-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: various metadata endpoints/functions
  name: BurstIQ Metadata Util APIs API
  slug: burstiq-metadata-util-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Set of operations metrics in a secure data zone
  name: BurstIQ Metrics APIs API
  slug: burstiq-metrics-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: 'Reference OData v4 documentation for usage: https://www.odata.org/getting-started/'
  name: BurstIQ OData v4 APIs API
  slug: burstiq-odata-v4-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: Terms are managed for the developer's use to find, present terms to users and records acceptance
  name: BurstIQ SDZ Specific Term APIs API
  slug: burstiq-sdz-specific-term-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: System wallets are used for non-humans to perform functions in the platform; ie custodian, etc
  name: BurstIQ System Wallet APIs API
  slug: burstiq-system-wallet-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: User Groups are ways of identifying groups of users by name and referencing in various parts of the platform
  name: BurstIQ User Group APIs API
  slug: burstiq-user-group-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: For managing and obtaining information about user wallets
  name: BurstIQ User Wallet APIs API
  slug: burstiq-user-wallet-apis-api
- baseURL: https://api.burstiq.com
  baseurl_source: declared
  description: For interacting with wallets when the type of wallet (user or system) is unknown
  name: BurstIQ Wallet APIs API
  slug: burstiq-wallet-apis-api
artifact_total: 49
collections:
- collection_type: open
  name: LifeGraph APIs BlastAI APIs API
  slug: open-burstiq-blastai-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Customer Directory APIs API
  slug: open-burstiq-customer-directory-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Data Pipeline APIs API
  slug: open-burstiq-data-pipeline-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Data Pipeline Field Mapping Step APIs API
  slug: open-burstiq-data-pipeline-field-mapping-step-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Data Pipeline JS Transform Step APIs API
  slug: open-burstiq-data-pipeline-js-transform-step-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Data Pipeline Rule APIs API
  slug: open-burstiq-data-pipeline-rule-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Data Pipeline RuleSet Step APIs API
  slug: open-burstiq-data-pipeline-ruleset-step-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs DbSchema APIs API
  slug: open-burstiq-dbschema-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Dictionary Metadata APIs API
  slug: open-burstiq-dictionary-metadata-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Edge Definition Metadata APIs API
  slug: open-burstiq-edge-definition-metadata-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Glossary Metadata APIs API
  slug: open-burstiq-glossary-metadata-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Graph Chain APIs API
  slug: open-burstiq-graph-chain-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Job Manager APIs API
  slug: open-burstiq-job-manager-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Metadata Util APIs API
  slug: open-burstiq-metadata-util-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Metrics APIs API
  slug: open-burstiq-metrics-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs OData v4 APIs API
  slug: open-burstiq-odata-v4-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs SDZ Specific Term APIs API
  slug: open-burstiq-sdz-specific-term-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs System Wallet APIs API
  slug: open-burstiq-system-wallet-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs User Group APIs API
  slug: open-burstiq-user-group-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs User Wallet APIs API
  slug: open-burstiq-user-wallet-apis-api
- collection_type: open
  name: LifeGraph APIs BlastAI APIs Wallet APIs API
  slug: open-burstiq-wallet-apis-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://burstiq.com/feed/
- group: other
  href: https://artifacts.apis.io/burstiq/capabilities/burstiq-capability-edges.yml
  title: BurstIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/burstiq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/burstiq/agentic-access/burstiq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/burstiq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/burstiq/security/burstiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burstiq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/burstiq/authentication/burstiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/burstiq-authentication.yml
- group: agent
  href: https://artifacts.apis.io/burstiq/mcp/burstiq-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/burstiq-mcp.yml
- group: agent
  href: https://artifacts.apis.io/burstiq/llms/burstiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/burstiq-llms.txt
- group: other
  href: https://artifacts.apis.io/burstiq/overlays/burstiq-lifegraph-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/burstiq-lifegraph-overlay.yaml
- group: design
  href: https://artifacts.apis.io/burstiq/conformance/burstiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/burstiq-conformance.yml
- group: design
  href: https://artifacts.apis.io/burstiq/conventions/burstiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/burstiq-conventions.yml
- group: design
  href: https://artifacts.apis.io/burstiq/lifecycle/burstiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/burstiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/burstiq/data-model/burstiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/burstiq-data-model.yml
- group: build
  href: https://artifacts.apis.io/burstiq/packages/burstiq-packages.yml
  title: ''
  type: Packages
  url: packages/burstiq-packages.yml
- group: agent
  href: https://artifacts.apis.io/burstiq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.burstiq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.burstiq.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.burstiq.com/api-docs
- group: company
  title: ''
  type: Blog
  url: https://burstiq.com/blog
- group: operate
  title: ''
  type: Support
  url: https://burstiq.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://burstiq.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BurstIQ
- group: company
  title: ''
  type: Website
  url: https://burstiq.com
- group: other
  href: https://artifacts.apis.io/burstiq/privacy/burstiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/burstiq-privacy-policy.yml
created: '2026-07-17'
description: BurstIQ is a health-and-data technology company whose LifeGraph platform pairs a blockchain-secured knowledge graph (GraphChain) with granular consent-and-ownership wallets and configurable data pipelines to give enterprises trusted, agent-ready data. The LifeGraph REST API (OpenAPI 3.1, version 2.42.0) exposes 171 operations across GraphChain Smart Data Objects, user and system wallets, dictionaries, glossaries, edge definitions, data pipelines, job management, and an OData v4 query surface, secured with bearer (JWT) authentication. BurstIQ was surfaced as a 500 Global portfolio company and enriched into the API Evangelist network.
image: https://burstiq.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: BurstIQ
nav: Providers
network: true
overview: 'BurstIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including BlastAI APIs API, Customer Directory APIs API, Data Pipeline APIs API, and 18 more. Tagged areas include Company, Health, Data, Blockchain, and Knowledge Graph.


  The BurstIQ catalog on APIs.io includes 1 Spectral governance ruleset.


  BurstIQ''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 18 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: BurstIQ API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 9
  slug: burstiq-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 31.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.88
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 57.5
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/burstiq/burstiq-2026-07-25T204112.png
security:
- kind: authentication
  name: BurstIQ Authentication
  slug: burstiq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BurstIQ Domain Security
  slug: burstiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Build and trial-run a LifeGraph data pipeline
  slug: burstiq-data-pipeline-run
  url: https://artifacts.apis.io/burstiq/skills/burstiq-data-pipeline-run.md
- name: Manage a GraphChain asset lifecycle
  slug: burstiq-graphchain-asset-lifecycle
  url: https://artifacts.apis.io/burstiq/skills/burstiq-graphchain-asset-lifecycle.md
- name: Manage LifeGraph user wallets
  slug: burstiq-user-wallet-management
  url: https://artifacts.apis.io/burstiq/skills/burstiq-user-wallet-management.md
slug: burstiq
tags:
- Company
- Health
- Data
- Blockchain
- Knowledge Graph
- Consent
- AI Agents
website: https://burstiq.com
---
