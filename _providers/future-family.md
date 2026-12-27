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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Future Family Agentic Access
  operation_count: 15
  slug: future-family-agentic-access
  summary_line: 15 operations · 2 acting
api_count: 1
apis:
- description: The Download Batch Job Report API from Future Family — 1 operation(s) for download batch job report.
  name: Future Family Download Batch Job Report API
  slug: future-family-download-batch-job-report-api
- description: The Download Contract Error File API from Future Family — 1 operation(s) for download contract error file.
  name: Future Family Download Contract Error File API
  slug: future-family-download-contract-error-file-api
- description: The Download Contract Report API from Future Family — 1 operation(s) for download contract report.
  name: Future Family Download Contract Report API
  slug: future-family-download-contract-report-api
- description: The Download Error File API from Future Family — 1 operation(s) for download error file.
  name: Future Family Download Error File API
  slug: future-family-download-error-file-api
- description: The Download Job Run History API from Future Family — 1 operation(s) for download job run history.
  name: Future Family Download Job Run History API
  slug: future-family-download-job-run-history-api
- description: The File Processing API from Future Family — 1 operation(s) for file processing.
  name: Future Family File Processing API
  slug: future-family-file-processing-api
- description: The Get Batch Job History API from Future Family — 1 operation(s) for get batch job history.
  name: Future Family Get Batch Job History API
  slug: future-family-get-batch-job-history-api
- description: The Get Batch Jobs API from Future Family — 1 operation(s) for get batch jobs.
  name: Future Family Get Batch Jobs API
  slug: future-family-get-batch-jobs-api
- description: The Healthz API from Future Family — 1 operation(s) for healthz.
  name: Future Family Healthz API
  slug: future-family-healthz-api
- description: The Sales Summary API from Future Family — 6 operation(s) for sales summary.
  name: Future Family Sales Summary API
  slug: future-family-sales-summary-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/future-family/agentic-access/future-family-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/future-family-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/future-family/rules/future-family-rules.yml
  title: ''
  type: Spectral
  url: rules/future-family-rules.yml
- group: design
  href: https://artifacts.apis.io/future-family/json-ld/future-family-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/future-family-context.jsonld
- group: design
  href: https://artifacts.apis.io/future-family/vocabulary/future-family-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/future-family-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/future-family/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/future-family/data-model/future-family-data-model.yml
  title: ''
  type: DataModel
  url: data-model/future-family-data-model.yml
- group: design
  href: https://artifacts.apis.io/future-family/errors/future-family-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/future-family-problem-types.yml
- group: design
  href: https://artifacts.apis.io/future-family/conformance/future-family-conformance.yml
  title: ''
  type: Conformance
  url: conformance/future-family-conformance.yml
- group: other
  href: https://artifacts.apis.io/future-family/hosts/future-family-hosts.yml
  title: ''
  type: Hosts
  url: hosts/future-family-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.futurefamily.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.futurefamily.com/apply/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.futurefamily.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.futurefamily.com/press
- group: auth
  href: https://artifacts.apis.io/future-family/security/future-family-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/future-family-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.futurefamily.com/
coverage:
  checked: '2026-12-02'
  detail: No owned OpenAPI spec was found; the only spec discovered belongs to a different service.
  evidence:
  - status: 200
    url: https://file-status-api.prd.futurefamily.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Future Family offers new levels of care support for IVF and egg freezing with a stress-free way to pay. It provides fertility financing solutions, including loans for IVF cycles, egg freezing, and related reproductive health expenses, helping individuals and families manage the high costs of infertility treatments while preserving financial stability. The platform partners with clinics to offer transparent pricing and flexible repayment options, aiming to make family planning more accessible.
image: https://storage.googleapis.com/futurefamily-images/og-father-with-baby.jpg
jsonld:
- class_count: 4
  name: Future Family Context
  property_count: 6
  slug: future-family-context
layout: provider
modified: '2026-12-02'
name: Future Family
nav: Providers
network: true
overview: 'Future Family publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Download Batch Job Report API, Download Contract Error File API, Download Contract Report API, and 7 more. Tagged areas include Fertility Financing, IVF Loans, Clinic Matching, Patient Support, and Medication Discounts.


  The Future Family catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Future Family''s developer surface includes signup flow and 14 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Future Family API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 3
  slug: future-family-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 16.6
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 48.4
    developer_ergonomics: 1.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/future-family/future-family-2026-12-08T211132.png
security:
- kind: domain-security
  name: Future Family Domain Security
  slug: future-family-domain-security
  summary_line: TLSv1.3 · DMARC
slug: future-family
tags:
- Fertility Financing
- IVF Loans
- Clinic Matching
- Patient Support
- Medication Discounts
- Reimbursement Insurance
website: https://www.futurefamily.com/
---
