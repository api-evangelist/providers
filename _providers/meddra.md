---
access_model:
  confidence: high
  label: Annual subscription - free for regulatory authorities and non-profits, sliding-scale fee for commercial
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Meddra Agentic Access
  operation_count: 16
  slug: meddra-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The DataImpact API from Meddra — 1 operation(s) for dataimpact.
  name: Meddra Data Impact API
  phrasing_intents:
  - id: postApiDi
    intent: Compare MedDRA versions for data impact
    question: Which MedDRA terms changed between two versions?
  phrasing_ops: 1
  slug: meddra-dataimpact-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Details API from Meddra — 1 operation(s) for details.
  name: Meddra Details API
  phrasing_intents:
  - id: postApiDetail
    intent: Get MedDRA term details
    question: What does a MedDRA term code mean in a given language?
  phrasing_ops: 1
  slug: meddra-details-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Download API from Meddra — 1 operation(s) for download.
  name: Meddra Download API
  phrasing_intents:
  - id: getApiDownldByLangByVerByFileByFormat
    intent: Download MedDRA terms in a given language and version
    question: Can I download MedDRA terms for a specific language and version?
  phrasing_ops: 1
  slug: meddra-download-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Export API from Meddra — 1 operation(s) for export.
  name: Meddra Export API
  phrasing_intents:
  - id: postApiExport
    intent: Export MedDRA terms for a browser view
    question: How do I export MedDRA terms for a browser view?
  phrasing_ops: 1
  slug: meddra-export-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The GetTop API from Meddra — 1 operation(s) for gettop.
  name: Meddra Get Top API
  phrasing_intents:
  - id: postApiGt
    intent: Get top-level MedDRA terms
    question: How do I get the top-level terms for a MedDRA code?
  phrasing_ops: 1
  slug: meddra-gettop-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Hierarchy API from Meddra — 1 operation(s) for hierarchy.
  name: Meddra Hierarchy API
  phrasing_intents:
  - id: postApiHier
    intent: Get a hierarchy analysis of terms
    question: How do I get the hierarchy of MedDRA terms for a given language and version?
  phrasing_ops: 1
  slug: meddra-hierarchy-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The History API from Meddra — 2 operation(s) for history.
  name: Meddra History API
  phrasing_intents:
  - id: getApiHistByCodeByHtypeByLangByRsview
    intent: Get MedDRA history for a term code
    question: What was the history of a MedDRA term code in a given language and record status view?
  - id: getApiHistByTermByLangByRsview
    intent: Look up MedDRA terms in the history
    question: Can I see how a MedDRA term has changed over time in the history?
  phrasing_ops: 2
  slug: meddra-history-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Language API from Meddra — 1 operation(s) for language.
  name: Meddra Language API
  phrasing_intents:
  - id: getApiLangByLangt
    intent: List languages available for MedDRA
    question: Which language keys can I use to request MedDRA terms?
  phrasing_ops: 1
  slug: meddra-language-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Release API from Meddra — 1 operation(s) for release.
  name: Meddra Release API
  phrasing_intents:
  - id: getApiRel
    intent: List MedDRA releases
    question: Which MedDRA releases are available to download?
  phrasing_ops: 1
  slug: meddra-release-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Search API from Meddra — 1 operation(s) for search.
  name: Meddra Search API
  phrasing_intents:
  - id: postApiSearch
    intent: Search MedDRA terms by keyword
    question: How do I search MedDRA terms for adverse event synonyms in a given language?
  phrasing_ops: 1
  slug: meddra-search-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The SMQ API from Meddra — 1 operation(s) for smq.
  name: Meddra SMQ API
  phrasing_intents:
  - id: postApiSmqa
    intent: Get SMQ analysis input
    question: Can I get the analysis input for a set of SMQs?
  phrasing_ops: 1
  slug: meddra-smq-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Status API from Meddra — 1 operation(s) for status.
  name: Meddra Status API
  phrasing_intents:
  - id: getApiStatus
    intent: Check the MedDRA API status
    question: Is the MedDRA API up and responding?
  phrasing_ops: 1
  slug: meddra-status-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The SValidation API from Meddra — 1 operation(s) for svalidation.
  name: Meddra S Validation API
  phrasing_intents:
  - id: postApiSv
    intent: Validate a list of MedDRA IDs
    question: How do I check whether a list of MedDRA IDs is valid?
  phrasing_ops: 1
  slug: meddra-svalidation-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The Type API from Meddra — 1 operation(s) for type.
  name: Meddra Type API
  phrasing_intents:
  - id: postApiType
    intent: Get MedDRA hierarchy for a term
    question: How do I get the parents and children of a MedDRA term?
  phrasing_ops: 1
  slug: meddra-type-api
- baseURL: https://mapisbx.meddra.org
  baseurl_source: declared
  description: The VersionR API from Meddra — 1 operation(s) for versionr.
  name: Meddra Version R API
  phrasing_intents:
  - id: postApiVr
    intent: Compare MedDRA versions for data impact
    question: What changed between two MedDRA versions?
  phrasing_ops: 1
  slug: meddra-versionr-api
artifact_total: 29
common:
- group: company
  title: ''
  type: Website
  url: https://www.meddra.org/
- group: start
  title: ''
  type: Portal
  url: https://www.meddra.org/meddra-apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.meddra.org/meddra-apis
- group: docs
  title: ''
  type: Documentation
  url: https://www.meddra.org/meddra-apis
- group: docs
  title: ''
  type: APIReference
  url: https://mapisbx.meddra.org/index.html
- group: operate
  title: ''
  type: Support
  url: https://www.meddra.org/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meddra.org/subscription-rates
- group: start
  title: ''
  type: SignUp
  url: https://www.meddra.org/subscription/subscription-form
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meddra-msso
- group: other
  title: ''
  type: X-Downloads
  url: https://www.meddra.org/software-packages
- group: start
  title: Swagger console
  type: Console
  url: https://mapisbx.meddra.org/index.html
- group: auth
  href: https://artifacts.apis.io/meddra/authentication/meddra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meddra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meddra/scopes/meddra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/meddra-scopes.yml
- group: agent
  href: https://artifacts.apis.io/meddra/well-known/meddra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meddra-well-known.yml
- group: auth
  href: https://artifacts.apis.io/meddra/security/meddra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meddra-domain-security.yml
- group: design
  href: https://artifacts.apis.io/meddra/conventions/meddra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meddra-conventions.yml
- group: design
  href: https://artifacts.apis.io/meddra/errors/meddra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meddra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meddra/lifecycle/meddra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meddra-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/meddra/changelog/meddra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/meddra-changelog.yml
- group: design
  href: https://artifacts.apis.io/meddra/conformance/meddra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meddra-conformance.yml
- group: auth
  href: https://artifacts.apis.io/meddra/conformance/meddra-conformance.yml
  title: ''
  type: Compliance
  url: conformance/meddra-conformance.yml
- group: start
  href: https://artifacts.apis.io/meddra/sandbox/meddra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/meddra-sandbox.yml
- group: design
  href: https://artifacts.apis.io/meddra/data-model/meddra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meddra-data-model.yml
- group: build
  href: https://artifacts.apis.io/meddra/packages/meddra-packages.yml
  title: ''
  type: Packages
  url: packages/meddra-packages.yml
- group: agent
  href: https://artifacts.apis.io/meddra/llms/meddra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meddra-llms.txt
- group: other
  href: https://artifacts.apis.io/meddra/overlays/meddra-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/meddra-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/meddra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/meddra/mcp/meddra-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/meddra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meddra/agentic-access/meddra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meddra-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/meddra/plans/meddra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meddra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meddra/rate-limits/meddra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meddra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meddra/finops/meddra-finops.yml
  title: ''
  type: FinOps
  url: finops/meddra-finops.yml
- group: design
  href: https://artifacts.apis.io/meddra/rules/meddra-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/meddra-jsonschema-spectral-rules.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/meddra/refs/heads/main/json-schema/meddra-term-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/meddra/refs/heads/main/json-ld/meddra-context.jsonld
created: '2026-05-03'
description: 'MedDRA (Medical Dictionary for Regulatory Activities) is the clinically validated international medical terminology developed under the auspices of the International Council for Harmonisation (ICH) and used by regulatory authorities and the regulated biopharmaceutical industry for adverse event coding, drug safety reporting and pharmacovigilance. It is maintained by the MedDRA Maintenance and Support Services Organization (MSSO), which publishes a new version twice a year in English and more than a dozen translations. The MSSO operates a REST API programme so subscribers can embed MedDRA term search, hierarchy navigation (SOC, HLGT, HLT, PT, LLT), SMQ analysis, version-impact reporting and subscription validation in their own pharmacovigilance and clinical systems. Two API environments are operated: a GxP-assessed one carrying four APIs for validated systems, and a wider non-GxP environment carrying sixteen. Access requires an MSSO subscription.'
finops:
- has_sources: true
  method: derived
  name: Meddra Finops
  primary_unit: ''
  service_category: ''
  slug: meddra-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meddra.png
json_schemas:
- name: MedDRA Term
  property_count: 9
  slug: meddra-term
jsonld:
- class_count: 2
  name: Meddra Context
  property_count: 13
  slug: meddra-context
layout: provider
modified: '2026-09-17'
name: Meddra
nav: Providers
network: true
overview: 'Meddra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Data Impact API, Details API, Download API, and 12 more. Tagged areas include Medical Terminology, Pharmacovigilance, Drug Safety, Adverse Events, and Regulatory.


  The Meddra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Meddra''s developer surface includes developer portal, documentation, API reference, support, pricing, signup flow, developer console, and 28 more developer resources.'
plans:
- name: Meddra Plans Pricing
  plan_count: 11
  slug: meddra-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Meddra Rate Limits
  slug: meddra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Meddra — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: meddra-jsonschema-spectral-rules
scopes:
- name: Meddra Scopes
  scope_count: 3
  slug: meddra-scopes
  summary_line: 3 scopes · implicit
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 12.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.94
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.7
    catalog_earned_first_party: 12.0
    catalog_gap: 49.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 28.0
    contract_quality: 55.0
    developer_ergonomics: 27.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meddra/meddra-2026-06-20T185114.png
security:
- kind: authentication
  name: Meddra Authentication
  slug: meddra-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Meddra Domain Security
  slug: meddra-domain-security
  summary_line: TLSv1.3
skill_count: 4
skills:
- name: meddra-check-access-and-subscription
  slug: meddra-check-access-and-subscription
  url: https://artifacts.apis.io/meddra/skills/meddra-check-access-and-subscription.md
- name: meddra-code-an-adverse-event
  slug: meddra-code-an-adverse-event
  url: https://artifacts.apis.io/meddra/skills/meddra-code-an-adverse-event.md
- name: meddra-smq-analysis
  slug: meddra-smq-analysis
  url: https://artifacts.apis.io/meddra/skills/meddra-smq-analysis.md
- name: meddra-version-impact
  slug: meddra-version-impact
  url: https://artifacts.apis.io/meddra/skills/meddra-version-impact.md
slug: meddra
tags:
- Medical Terminology
- Pharmacovigilance
- Drug Safety
- Adverse Events
- Regulatory
- Clinical Trials
- Healthcare
- Life Sciences
- Standards
- Ontology
website: https://www.meddra.org/
---
