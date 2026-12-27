---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: LogicGate Agentic Access
  operation_count: 43
  slug: logicgate-agentic-access
  summary_line: 43 operations · 24 acting
api_count: 1
apis:
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: An Access Audit captures information about access related events such as logins and logouts associated with a user.
  name: LogicGate Access Audit API
  slug: logicgate-access-audit-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: An [Application](https://help.logicgate.com/hc/en-us/articles/4402674055572-Create-a-new-Application) is a collection of Workflows, Steps, and logic that collectively solve a business use case
  name: LogicGate Application API
  slug: logicgate-application-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: 'Getting Started: How to create an [API Access Token](https://www.logicgate.com/developer/risk-cloud-api-authentication/) to begin integrating with the Risk Cloud API'
  name: LogicGate Authentication API
  slug: logicgate-authentication-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: A [Conditional Edge Path](https://help.logicgate.com/hc/en-us/articles/4402683114004-Work-with-Paths#conditional-edge-paths) defines an alternative route that a Record might need to follow if specific
  name: LogicGate Edge Path API
  slug: logicgate-edge-path-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: A [Field](https://help.logicgate.com/hc/en-us/articles/4402674064020-Create-Fields) is used to capture information from and display information to users in a Workflow
  name: LogicGate Field API
  slug: logicgate-field-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: API endpoints for determining the next path(s) in a workflow, including routing and step information.
  name: LogicGate Next Path API
  slug: logicgate-next-path-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: A [Record](https://help.logicgate.com/hc/en-us/articles/4402683104020-Complete-a-Record) is a form that can capture information, store cataloged data, and link to other Records as it moves through eac
  name: LogicGate Record API
  slug: logicgate-record-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: 'A [Redirect Path](https://help.logicgate.com/hc/en-us/articles/4402683115156-Selected-Redirects) gives end users access to Redirect a Record to any Step in the Workflow other than the Default Path or '
  name: LogicGate Redirect Path API
  slug: logicgate-redirect-path-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: A [Step](https://help.logicgate.com/hc/en-us/articles/4402674059668-Create-a-Step) lives in a Workflow and is configured with a set of Sections, Subsections and Fields to create a form
  name: LogicGate Step API
  slug: logicgate-step-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: A [Workflow](https://help.logicgate.com/hc/en-us/articles/4402683108756-Create-a-new-Workflow) is a combination of Steps, Paths, Fields, and routing logic that combine to form a system in an Applicati
  name: LogicGate Workflow API
  slug: logicgate-workflow-api
- baseURL_template: https://{env}.logicgate.com
  baseurl_source: spec_template
  description: A [Workflow Map](https://help.logicgate.com/hc/en-us/articles/4402683117588) represents a relationship between two Workflows
  name: LogicGate Workflow Map API
  slug: logicgate-workflow-map-api
artifact_total: 32
collections:
- collection_type: open
  name: Risk Cloud Access Audit API
  slug: open-logicgate-access-audit-api
- collection_type: open
  name: Risk Cloud Access Audit Application API
  slug: open-logicgate-application-api
- collection_type: open
  name: Risk Cloud Access Audit Authentication API
  slug: open-logicgate-authentication-api
- collection_type: open
  name: Risk Cloud Access Audit Edge Path API
  slug: open-logicgate-edge-path-api
- collection_type: open
  name: Risk Cloud Access Audit Field API
  slug: open-logicgate-field-api
- collection_type: open
  name: Risk Cloud Access Audit Next Path API
  slug: open-logicgate-next-path-api
- collection_type: open
  name: Risk Cloud Access Audit Record API
  slug: open-logicgate-record-api
- collection_type: open
  name: Risk Cloud Access Audit Redirect Path API
  slug: open-logicgate-redirect-path-api
- collection_type: open
  name: Risk Cloud Access Audit Step API
  slug: open-logicgate-step-api
- collection_type: open
  name: Risk Cloud Access Audit Workflow API
  slug: open-logicgate-workflow-api
- collection_type: open
  name: Risk Cloud Access Audit Workflow Map API
  slug: open-logicgate-workflow-map-api
common:
- group: commercial
  href: https://artifacts.apis.io/logicgate/plans/logicgate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/logicgate-plans-pricing.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.logicgate.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.logicgate.com/v2/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.logicgate.com/v2/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.logicgate.com/developer/risk-cloud-api-getting-started/
- group: operate
  title: ''
  type: Support
  url: https://help.logicgate.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LogicGateTech
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/logicgate-postman/logicgate-risk-cloud-api/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.logicgate.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.logicgate.com/privacy-policy/
- group: docs
  href: https://artifacts.apis.io/logicgate/openapi/_original/logicgate-risk-cloud-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/logicgate-risk-cloud-openapi-original.json
- group: auth
  href: https://artifacts.apis.io/logicgate/authentication/logicgate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logicgate-authentication.yml
- group: design
  href: https://artifacts.apis.io/logicgate/conventions/logicgate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logicgate-conventions.yml
- group: design
  href: https://artifacts.apis.io/logicgate/errors/logicgate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logicgate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logicgate/lifecycle/logicgate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logicgate-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/logicgate/changelog/logicgate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logicgate-changelog.yml
- group: design
  href: https://artifacts.apis.io/logicgate/data-model/logicgate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logicgate-data-model.yml
- group: design
  href: https://artifacts.apis.io/logicgate/conformance/logicgate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logicgate-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.logicgate.com/
- group: other
  href: https://artifacts.apis.io/logicgate/overlays/logicgate-risk-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/logicgate-risk-cloud-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/logicgate/mcp/logicgate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/logicgate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/logicgate/llms/logicgate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logicgate-llms.txt
- group: agent
  href: https://artifacts.apis.io/logicgate/agentic-access/logicgate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logicgate-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/logicgate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/logicgate/well-known/logicgate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logicgate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/logicgate/well-known/logicgate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/logicgate-security.txt
- group: auth
  href: https://artifacts.apis.io/logicgate/security/logicgate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logicgate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logicgate/security/logicgate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/logicgate-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.logicgate.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/logicgate/security/logicgate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logicgate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logicgate.com/
- group: other
  href: https://artifacts.apis.io/logicgate/privacy/logicgate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logicgate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/logicgate/compliance/logicgate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/logicgate-compliance.yml
created: '2026-07-17'
description: LogicGate is the maker of Risk Cloud, a no-code governance, risk, and compliance (GRC) platform that lets teams design, automate, and connect their risk and compliance programs. The Risk Cloud API v2 is an API-first, RESTful interface for managing the building blocks of a Risk Cloud environment - Applications, Workflows, Workflow Maps, Steps, Paths (edge/next/redirect), Fields, Records, and Access Audits - so organizations can integrate, automate, and build custom workflows against their risk data. Authentication is an HTTP bearer "API Token" minted via HTTP basic against the token endpoint, and API access requires the paid API Access add-on. The v2 OpenAPI 3.1 specification is published on GitHub as the single source of truth, alongside a Postman collection and interactive documentation.
finops:
- has_sources: true
  method: derived
  name: LogicGate Finops
  primary_unit: ''
  service_category: ''
  slug: logicgate-finops
  template: true
image: https://www.logicgate.com/wp-content/uploads/img-grid-01.png
layout: provider
modified: '2026-07-20'
name: LogicGate
nav: Providers
network: true
overview: 'LogicGate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Access Audit API, Application API, Authentication API, and 8 more. Tagged areas include Company, GRC, Governance Risk and Compliance, Risk Management, and Compliance.


  The LogicGate catalog on APIs.io includes 1 Spectral governance ruleset.


  LogicGate''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, changelog, and 26 more developer resources.'
plans:
- name: LogicGate Plans Pricing
  plan_count: 0
  slug: logicgate-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: LogicGate API Rules
  rule_count: 72
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 8
  slug: logicgate-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.29
  coverage:
    artifact_dirs: 31
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 71.8
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/logicgate/logicgate-2026-07-25T225458.png
security:
- kind: authentication
  name: LogicGate Authentication
  slug: logicgate-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: LogicGate Domain Security
  slug: logicgate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LogicGate Vulnerability Disclosure
  slug: logicgate-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LogicGate Trust Center
  slug: logicgate-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
skill_count: 2
skills:
- name: Build a Risk Cloud workflow with steps and paths
  slug: logicgate-build-workflow
  url: https://artifacts.apis.io/logicgate/skills/logicgate-build-workflow.md
- name: Read and export Risk Cloud records
  slug: logicgate-export-records
  url: https://artifacts.apis.io/logicgate/skills/logicgate-export-records.md
slug: logicgate
tags:
- Company
- GRC
- Governance Risk and Compliance
- Risk Management
- Compliance
- Workflow Automation
- Audit
- No-Code
website: https://logicgate.com/
---
