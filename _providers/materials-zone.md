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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Materials Zone Agentic Access
  operation_count: 35
  slug: materials-zone-agentic-access
  summary_line: 35 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Files are used to store data not related to specific items.
  name: Materials Zone Files API
  slug: materials-zone-files-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Folders are used to organize other Folders and Tables.
  name: Materials Zone Folders API
  slug: materials-zone-folders-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Items are the rows in tables.
  name: Materials Zone Items API
  slug: materials-zone-items-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Jobs are used to perform long running tasks.
  name: Materials Zone Jobs API
  slug: materials-zone-jobs-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Measurements are the files that are uploaded to the system and can be parsed.
  name: Materials Zone Measurements API
  slug: materials-zone-measurements-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Parameters are used to define the structure of columns in tables.
  name: Materials Zone Parameters API
  slug: materials-zone-parameters-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Parsers are used to convert instrument specific output files to a MaterialsZone common format.
  name: Materials Zone Parsers API
  slug: materials-zone-parsers-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Protocols are used to group parameters in tables.
  name: Materials Zone Protocols API
  slug: materials-zone-protocols-api
- baseURL: https://api.materials.zone/v2beta1
  baseurl_source: declared
  description: Tables are organized in folders, and contain Items.
  name: Materials Zone Tables API
  slug: materials-zone-tables-api
artifact_total: 25
collections:
- collection_type: open
  name: Materials Zone files API
  slug: open-materials-zone-files-api
- collection_type: open
  name: Materials Zone files folders API
  slug: open-materials-zone-folders-api
- collection_type: open
  name: Materials Zone files items API
  slug: open-materials-zone-items-api
- collection_type: open
  name: Materials Zone files jobs API
  slug: open-materials-zone-jobs-api
- collection_type: open
  name: Materials Zone files measurements API
  slug: open-materials-zone-measurements-api
- collection_type: open
  name: Materials Zone files parameters API
  slug: open-materials-zone-parameters-api
- collection_type: open
  name: Materials Zone files parsers API
  slug: open-materials-zone-parsers-api
- collection_type: open
  name: Materials Zone files protocols API
  slug: open-materials-zone-protocols-api
- collection_type: open
  name: Materials Zone files tables API
  slug: open-materials-zone-tables-api
common:
- group: agent
  href: https://artifacts.apis.io/materials-zone/mcp/materials-zone-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/materials-zone-mcp.yml
- group: docs
  href: https://artifacts.apis.io/materials-zone/openapi/_original/materials-zone-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/materials-zone-openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.materials.zone/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.materials.zone/
- group: docs
  title: ''
  type: APIReference
  url: https://api.materials.zone/v2beta1/swagger.json
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.materials.zone/
- group: auth
  href: https://artifacts.apis.io/materials-zone/authentication/materials-zone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/materials-zone-authentication.yml
- group: design
  href: https://artifacts.apis.io/materials-zone/conventions/materials-zone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/materials-zone-conventions.yml
- group: design
  href: https://artifacts.apis.io/materials-zone/errors/materials-zone-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/materials-zone-problem-types.yml
- group: design
  href: https://artifacts.apis.io/materials-zone/data-model/materials-zone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/materials-zone-data-model.yml
- group: design
  href: https://artifacts.apis.io/materials-zone/lifecycle/materials-zone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/materials-zone-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/materials-zone/conformance/materials-zone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/materials-zone-conformance.yml
- group: other
  href: https://artifacts.apis.io/materials-zone/overlays/materials-zone-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/materials-zone-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/materials-zone/llms/materials-zone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/materials-zone-llms.txt
- group: agent
  href: https://artifacts.apis.io/materials-zone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/materials-zone/agentic-access/materials-zone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/materials-zone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/materials-zone/security/materials-zone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/materials-zone-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.materials.zone/blog
- group: start
  title: ''
  type: Login
  url: https://app.materials.zone/signin
- group: operate
  title: ''
  type: Support
  url: mailto:contact@materials.zone
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.materials.zone/legals/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.materials.zone/legals/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.materials.zone/
- group: commercial
  href: https://artifacts.apis.io/materials-zone/terms/materials-zone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/materials-zone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/materials-zone/privacy/materials-zone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/materials-zone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/materials-zone/eligibility/materials-zone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/materials-zone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/materials-zone/ai-preferences/materials-zone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/materials-zone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/materials-zone/data-license/materials-zone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/materials-zone-data-license.yml
created: '2026-07-17'
description: Materials Zone (MaterialsZone) is a materials-informatics platform that centralizes materials R&D data into a single, structured source of truth. Its RESTful API integrates with lab instruments and supports Python scripts and analytical tools, letting teams automate workflows, connect diverse data sources, and run domain-specific analysis. Data is organized as Folders > Tables > Items, enriched with Parameters, Values, Measurements, Protocols and Parsers, with per-organization data segregation and encryption in transit and at rest. The company is a portfolio company of Insight Partners.
image: https://cdn.prod.website-files.com/66a76467298c454de539f7aa/66cef238e96d8f1502659d8f_WebClip%20%20256x256.png
layout: provider
modified: '2026-07-20'
name: Materials Zone
nav: Providers
network: true
overview: 'Materials Zone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Files API, Folders API, Items API, and 6 more. Tagged areas include Company, Materials Informatics, Materials Science, Research and Development, and Laboratory Data.


  The Materials Zone catalog on APIs.io includes 1 Spectral governance ruleset.


  Materials Zone''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, and 22 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Materials Zone API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: materials-zone-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.05
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/materials-zone/materials-zone-2026-07-25T230407.png
security:
- kind: authentication
  name: Materials Zone Authentication
  slug: materials-zone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Materials Zone Domain Security
  slug: materials-zone-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Build a data table and add items
  slug: materials-zone-build-table-and-add-items
  url: https://artifacts.apis.io/materials-zone/skills/materials-zone-build-table-and-add-items.md
- name: Ingest instrument measurements with a parser
  slug: materials-zone-ingest-measurements-with-parser
  url: https://artifacts.apis.io/materials-zone/skills/materials-zone-ingest-measurements-with-parser.md
- name: Page through all items in a table
  slug: materials-zone-paginate-table-items
  url: https://artifacts.apis.io/materials-zone/skills/materials-zone-paginate-table-items.md
slug: materials-zone
tags:
- Company
- Materials Informatics
- Materials Science
- Research and Development
- Laboratory Data
- Data Management
- Life Sciences
website: https://www.materials.zone/
---
