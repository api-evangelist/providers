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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.voa.health
  baseurl_source: contract
  description: The Authentication API from VOA Health — 1 operation(s) for authentication.
  name: VOA Health Authentication API
  slug: voa-health-authentication-api
- baseURL: https://integration.voa.health/v1
  baseurl_source: declared
  description: Submit, query, replace, and delete clinical records on the RNDS national bus.
  name: VOA Health RNDS API
  slug: voa-health-rnds-api
artifact_total: 9
collections:
- collection_type: open
  name: Voa Integration Identify Authentication API
  slug: open-voa-health-authentication-api
- collection_type: open
  name: Voa Integration Identify Authentication RNDS API
  slug: open-voa-health-rnds-api
common:
- group: agent
  href: https://artifacts.apis.io/voa-health/mcp/voa-health-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/voa-health-hosted-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://voa.health
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.voa.health
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voa.health
- group: docs
  title: ''
  type: APIReference
  url: https://docs.voa.health/integracao/rnds/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.voa.health/inicio/quickstart
- group: company
  title: ''
  type: Blog
  url: https://voa.health/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.voa.health
- group: operate
  title: ''
  type: Support
  url: mailto:integration@voahealth.com
- group: docs
  href: https://artifacts.apis.io/voa-health/openapi/_original/voa-health-rnds-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/voa-health-rnds-openapi.yml
- group: other
  href: https://artifacts.apis.io/voa-health/overlays/voa-health-rnds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/voa-health-rnds-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/voa-health/authentication/voa-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voa-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/voa-health/errors/voa-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voa-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voa-health/conventions/voa-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voa-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/voa-health/conformance/voa-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voa-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/voa-health/conformance/voa-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/voa-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/voa-health/lifecycle/voa-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voa-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/voa-health/llms/voa-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voa-health-llms.txt
- group: design
  href: https://artifacts.apis.io/voa-health/components/voa-health-components.yml
  title: ''
  type: Components
  url: components/voa-health-components.yml
- group: start
  href: https://artifacts.apis.io/voa-health/sandbox/voa-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/voa-health-sandbox.yml
- group: design
  href: https://artifacts.apis.io/voa-health/data-model/voa-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voa-health-data-model.yml
- group: agent
  href: https://artifacts.apis.io/voa-health/mcp/voa-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/voa-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voa-health/well-known/voa-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voa-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/voa-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/voa-health/security/voa-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voa-health-domain-security.yml
created: '2026-07-17'
description: Voa is a Brazilian healthcare-technology company providing an AI clinical documentation and patient-monitoring assistant that embeds directly into electronic patient record (EHR/PEP) systems, used by 60,000+ physicians across 1M+ consultations. Voa exposes integration surfaces — an embeddable plugin, an iFrame widget, and a browser extension — plus a REST integration API and an RNDS API that submits finalized clinical records to Brazil's Rede Nacional de Dados em Saúde (national health data network) in FHIR R4 using ICP-Brasil certificate authentication. Backed by Prosus Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voa-health.png
layout: provider
modified: '2026-07-21'
name: VOA Health
nav: Providers
network: true
overview: 'VOA Health publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Authentication API and RNDS API. Tagged areas include Company, Health, Healthcare, Clinical Documentation, and Electronic Health Records.


  The VOA Health catalog on APIs.io includes 1 Spectral governance ruleset.


  VOA Health''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 18 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: VOA Health API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 1
  slug: voa-health-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 12.1
      score: 12.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 16.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/voa-health/voa-health-2026-09-02T170203.png
security:
- kind: authentication
  name: VOA Health Authentication
  slug: voa-health-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: VOA Health Domain Security
  slug: voa-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: correct-or-remove-rnds-record
  slug: voa-health-correct-or-remove-rnds-record
  url: https://artifacts.apis.io/voa-health/skills/voa-health-correct-or-remove-rnds-record.md
- name: submit-clinical-record-to-rnds
  slug: voa-health-submit-clinical-record-to-rnds
  url: https://artifacts.apis.io/voa-health/skills/voa-health-submit-clinical-record-to-rnds.md
slug: voa-health
tags:
- Company
- Health
- Healthcare
- Clinical Documentation
- Electronic Health Records
- FHIR
- RNDS
- Artificial Intelligence
- Brazil
website: https://voa.health
---
