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
    pagination_ratio: na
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CodaMetrix Agentic Access
  operation_count: 8
  slug: codametrix-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://status.codametrix.com/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: The component tree for the CodaMetrix platform.
  name: CodaMetrix Components API
  slug: codametrix-components-api
- baseURL: https://status.codametrix.com/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: Unplanned incidents and their update timelines.
  name: CodaMetrix Incidents API
  slug: codametrix-incidents-api
- baseURL: https://status.codametrix.com/api/v2/
  baseurl_source: declared
  conformant_ops: 3
  description: Planned maintenance windows and their update timelines.
  name: CodaMetrix Scheduled Maintenances API
  slug: codametrix-scheduled-maintenances-api
- baseURL: https://status.codametrix.com/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: Overall page status rollup.
  name: CodaMetrix Status API
  slug: codametrix-status-api
- baseURL: https://status.codametrix.com/api/v2/
  baseurl_source: declared
  conformant_ops: 1
  description: Combined rollup of status, components, unresolved incidents and active/upcoming maintenances.
  name: CodaMetrix Summary API
  slug: codametrix-summary-api
artifact_total: 25
collections:
- collection_type: open
  name: CodaMetrix Status Components API
  slug: open-codametrix-components-api
- collection_type: open
  name: CodaMetrix Status Incidents API
  slug: open-codametrix-incidents-api
- collection_type: open
  name: CodaMetrix Status Scheduled Maintenances API
  slug: open-codametrix-scheduled-maintenances-api
- collection_type: open
  name: CodaMetrix Status API
  slug: open-codametrix-status-api
- collection_type: open
  name: CodaMetrix Status Summary API
  slug: open-codametrix-summary-api
common:
- group: agent
  href: https://artifacts.apis.io/codametrix/mcp/codametrix-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/codametrix-mcp.yml
- group: agent
  href: https://artifacts.apis.io/codametrix/agentic-access/codametrix-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codametrix-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/codametrix/security/codametrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codametrix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.codametrix.com/
- group: company
  title: ''
  type: Blog
  url: https://www.codametrix.com/resources
- group: operate
  title: ''
  type: Support
  url: mailto:hello@codametrix.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/684cc6638b0f0abf60033894/69efd0a7e96fba6f9ddd6d69_CodaMetrix_Privacy%20Policy-04-27-26.pdf
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codametrix.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.codametrix.com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.codametrix.com
- group: company
  title: ''
  type: Careers
  url: https://www.codametrix.com/careers
- group: other
  title: ''
  type: CaseStudies
  url: https://www.codametrix.com/case-studies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/codametrix/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/codametrix_stock/
- group: build
  href: https://artifacts.apis.io/codametrix/examples/codametrix-status-api-examples.yml
  title: ''
  type: Examples
  url: examples/codametrix-status-api-examples.yml
- group: auth
  href: https://artifacts.apis.io/codametrix/authentication/codametrix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codametrix-authentication.yml
- group: design
  href: https://artifacts.apis.io/codametrix/conventions/codametrix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codametrix-conventions.yml
- group: design
  href: https://artifacts.apis.io/codametrix/lifecycle/codametrix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codametrix-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codametrix/conformance/codametrix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codametrix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codametrix/well-known/codametrix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codametrix-well-known.yml
- group: agent
  href: https://artifacts.apis.io/codametrix/llms/codametrix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codametrix-llms.txt
- group: docs
  href: https://artifacts.apis.io/codametrix/openapi/_original/codametrix-status-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/codametrix-status-openapi.yml
- group: docs
  title: ''
  type: Documentation
  url: https://status.codametrix.com/api/
- group: design
  href: https://artifacts.apis.io/codametrix/errors/codametrix-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codametrix-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codametrix/data-model/codametrix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codametrix-data-model.yml
- group: docs
  href: https://artifacts.apis.io/codametrix/overlays/codametrix-status-overlay.yaml
  title: ''
  type: OpenAPIOverlay
  url: overlays/codametrix-status-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codametrix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: StatusHistory
  url: https://status.codametrix.com/history.atom
- group: company
  title: ''
  type: About
  url: https://www.codametrix.com/about
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/CMXCodaMetrix/
- group: other
  href: https://artifacts.apis.io/codametrix/privacy/codametrix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codametrix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codametrix/compliance/codametrix-compliance.yml
  title: ''
  type: Attestations
  url: compliance/codametrix-compliance.yml
created: '2026-08-02'
description: CodaMetrix is a Boston-based healthcare AI company that builds CMX CARE, an autonomous medical coding platform that translates clinical documentation into billing and diagnostic codes without human touch. Spun out of Mass General Brigham's physician billing organization in 2019, the platform combines machine learning, deep learning and natural language processing to produce a patient-centric, longitudinal view of the record and code across radiology, pathology, evaluation and management, endoscopy, emergency medicine and surgery. It is delivered as an AWS-hosted SaaS that integrates directly into the EHR (Epic Toolbox member, plus Cerner, Meditech and GE) rather than as a public developer API; the only publicly callable surface CodaMetrix operates is the unauthenticated Atlassian Statuspage Page API on status.codametrix.com. The company has raised $95M across Series A and Series B and was ranked No. 1 in the inaugural Best in KLAS category for autonomous medical coding.
examples:
- key_count: 2
  name: CodaMetrix Status Components
  slug: codametrix-status-components
- key_count: 2
  name: CodaMetrix Status Incidents Unresolved
  slug: codametrix-status-incidents-unresolved
- key_count: 2
  name: CodaMetrix Status Incidents
  slug: codametrix-status-incidents
- key_count: 2
  name: CodaMetrix Status Scheduled Maintenances Active
  slug: codametrix-status-scheduled-maintenances-active
- key_count: 2
  name: CodaMetrix Status Scheduled Maintenances Upcoming
  slug: codametrix-status-scheduled-maintenances-upcoming
- key_count: 2
  name: CodaMetrix Status Scheduled Maintenances
  slug: codametrix-status-scheduled-maintenances
- key_count: 2
  name: CodaMetrix Status Status
  slug: codametrix-status-status
- key_count: 5
  name: CodaMetrix Status Summary
  slug: codametrix-status-summary
image: https://cdn.prod.website-files.com/684cc6638b0f0abf60033894/6858a1d6db0f8dcba0f11337_CodaMetrix-CodeForBetter.png
layout: provider
modified: '2026-08-04'
name: CodaMetrix
nav: Providers
network: true
overview: 'CodaMetrix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Components API, Incidents API, Scheduled Maintenances API, and 2 more. Tagged areas include Company, Healthcare, Health Systems, Medical Coding, and Autonomous Coding.


  The CodaMetrix catalog on APIs.io includes 1 Spectral governance ruleset.


  CodaMetrix''s developer surface includes engineering blog, support, code examples, authentication, documentation, and 27 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CodaMetrix API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: codametrix-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    base: 37.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.12
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 31.8
    contract_quality: 18.9
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/codametrix/codametrix-2026-08-07T163535.png
security:
- kind: authentication
  name: CodaMetrix Authentication
  slug: codametrix-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: CodaMetrix Domain Security
  slug: codametrix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CodaMetrix Trust Center
  slug: codametrix-trust-center
  summary_line: SOC 2, SOC 2 Type 2, ISO 27001, HIPAA
skill_count: 2
skills:
- name: Check CodaMetrix platform status
  slug: codametrix-check-platform-status
  url: https://artifacts.apis.io/codametrix/skills/codametrix-check-platform-status.md
- name: Review CodaMetrix incident and maintenance history
  slug: codametrix-review-incident-history
  url: https://artifacts.apis.io/codametrix/skills/codametrix-review-incident-history.md
slug: codametrix
tags:
- Company
- Healthcare
- Health Systems
- Medical Coding
- Autonomous Coding
- Revenue Cycle Management
- Clinical Documentation
- Healthcare AI
- Machine Learning
- Natural Language Processing
- EHR Integration
- Status
website: https://www.codametrix.com/
---
