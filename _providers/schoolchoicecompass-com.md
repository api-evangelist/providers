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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: School Choice Compass Agentic Access
  operation_count: 5
  slug: schoolchoicecompass-com-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://schoolchoicecompass.com/data/v1
  baseurl_source: declared
  description: The Dataset.json API from School Choice Compass, for dataset.json.
  name: School Choice Compass Dataset.json API
  slug: schoolchoicecompass-com-dataset-json-api
- baseURL: https://schoolchoicecompass.com/data/v1
  baseurl_source: declared
  description: The Federal Credit.json API from School Choice Compass, for federal credit.json.
  name: School Choice Compass Federal Credit.json API
  slug: schoolchoicecompass-com-federal-credit-json-api
- baseURL: https://schoolchoicecompass.com/data/v1
  baseurl_source: declared
  description: The Jurisdictions API from School Choice Compass, for jurisdictions.
  name: School Choice Compass Jurisdictions API
  slug: schoolchoicecompass-com-jurisdictions-api
- baseURL: https://schoolchoicecompass.com/data/v1
  baseurl_source: declared
  description: The Jurisdictions.json API from School Choice Compass, for jurisdictions.json.
  name: School Choice Compass Jurisdictions.json API
  slug: schoolchoicecompass-com-jurisdictions-json-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/schoolchoicecompass-com/capabilities/schoolchoicecompass-com-capability-edges.yml
  title: School Choice Compass Business Capability Map
  type: CapabilityMap
  url: capabilities/schoolchoicecompass-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/schoolchoicecompass-com/agentic-access/schoolchoicecompass-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schoolchoicecompass-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/schoolchoicecompass-com/rules/schoolchoicecompass-com-rules.yml
  title: ''
  type: Spectral
  url: rules/schoolchoicecompass-com-rules.yml
- group: design
  href: https://artifacts.apis.io/schoolchoicecompass-com/json-ld/schoolchoicecompass-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schoolchoicecompass-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/schoolchoicecompass-com/vocabulary/schoolchoicecompass-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schoolchoicecompass-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/schoolchoicecompass-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/schoolchoicecompass-com/data-model/schoolchoicecompass-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schoolchoicecompass-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/schoolchoicecompass-com/errors/schoolchoicecompass-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schoolchoicecompass-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/schoolchoicecompass-com/conformance/schoolchoicecompass-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schoolchoicecompass-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/schoolchoicecompass-com/llms/schoolchoicecompass-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schoolchoicecompass-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/schoolchoicecompass-com/well-known/schoolchoicecompass-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schoolchoicecompass-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/schoolchoicecompass-com/hosts/schoolchoicecompass-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schoolchoicecompass-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/schoolchoicecompass-com/vendors/schoolchoicecompass-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schoolchoicecompass-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schoolchoicecompass.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schoolchoicecompass.com/privacy/
- group: auth
  href: https://artifacts.apis.io/schoolchoicecompass-com/security/schoolchoicecompass-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schoolchoicecompass-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schoolchoicecompass.com/
- group: docs
  title: ''
  type: Documentation
  url: https://schoolchoicecompass.com/open-data/
created: '2026-12-02'
description: School Choice Compass provides open data on United States private school choice programs, aggregating information about charter schools, voucher eligibility, and enrollment statistics. The platform offers downloadable JSON datasets that enable researchers, policymakers, and developers to analyze trends in school choice across states and districts. By making this data publicly accessible without authentication, it supports transparency and data-driven decision making in education policy.
image: https://schoolchoicecompass.com/og.png
json_schemas:
- name: Dataset
  property_count: 6
  slug: schoolchoicecompass-com-dataset
- name: FederalCredit
  property_count: 6
  slug: schoolchoicecompass-com-federal-credit
- name: JurisdictionList
  property_count: 3
  slug: schoolchoicecompass-com-jurisdiction-list
- name: Jurisdiction
  property_count: 12
  slug: schoolchoicecompass-com-jurisdiction
- name: SchoolList
  property_count: 9
  slug: schoolchoicecompass-com-school-list
jsonld:
- class_count: 11
  name: Schoolchoicecompass Com Context
  property_count: 59
  slug: schoolchoicecompass-com-context
layout: provider
modified: '2026-12-02'
name: School Choice Compass
nav: Providers
network: true
overview: 'School Choice Compass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Dataset.json API, Federal Credit.json API, Jurisdictions API, and 1 more. Tagged areas include Education, Data, Open Data, and School Choice.


  The School Choice Compass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  School Choice Compass'' developer surface includes documentation and 17 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: School Choice Compass API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: schoolchoicecompass-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 35.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.93
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 42.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 62.0
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: School Choice Compass Domain Security
  slug: schoolchoicecompass-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: dataset
  slug: schoolchoicecompass-com-dataset-skill
  url: https://artifacts.apis.io/schoolchoicecompass-com/skills/schoolchoicecompass-com-dataset-skill.md
slug: schoolchoicecompass-com
tags:
- Education
- Data
- Open Data
- School Choice
website: https://schoolchoicecompass.com/
---
