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
  band: agent-ready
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Publica Agentic Access
  operation_count: 21
  slug: openpublica-com-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- baseURL: https://api.openpublica.com
  baseurl_source: declared
  description: Coverage and production figures.
  name: Open Publica Corpus API
  slug: openpublica-com-corpus-api
- baseURL: https://api.openpublica.com
  baseurl_source: declared
  description: Adopted general-plan and budget documents.
  name: Open Publica Documents API
  slug: openpublica-com-documents-api
- baseURL: https://api.openpublica.com
  baseurl_source: declared
  description: Resolve and profile tracked governments.
  name: Open Publica Governments API
  slug: openpublica-com-governments-api
- baseURL: https://api.openpublica.com
  baseurl_source: declared
  description: Browse, search, and read meetings.
  name: Open Publica Meetings API
  slug: openpublica-com-meetings-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/openpublica-com/capabilities/openpublica-com-capability-edges.yml
  title: Open Publica Business Capability Map
  type: CapabilityMap
  url: capabilities/openpublica-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openpublica-com/agentic-access/openpublica-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openpublica-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openpublica-com/rules/openpublica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openpublica-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openpublica-com/json-ld/openpublica-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openpublica-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openpublica-com/vocabulary/openpublica-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openpublica-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openpublica-com/data-model/openpublica-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openpublica-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/openpublica-com/errors/openpublica-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openpublica-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openpublica-com/conformance/openpublica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openpublica-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openpublica-com/llms/openpublica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openpublica-com-llms.txt
- group: other
  href: https://artifacts.apis.io/openpublica-com/hosts/openpublica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openpublica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openpublica-com/vendors/openpublica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openpublica-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openpublica-com/security/openpublica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openpublica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openpublica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openpublica.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.openpublica.com/v1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openpublica.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openpublica.com/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openpublica.com/use-cases
- group: company
  title: ''
  type: About
  url: https://www.openpublica.com/about
created: '2026-11-19'
description: Open Publica is a project created by Isaac Torres to make local government meetings accessible. It provides free, searchable summaries, transcripts, and topic indexes of city council meetings across the United States. Users can browse without an account, while optional accounts allow saving cities and personalizing feeds. The service transcribes, summarizes, and categorizes public meeting records, aiming to increase transparency and civic engagement.
image: https://www.openpublica.com/openpublica_og.png
json_schemas:
- name: Document
  property_count: 10
  slug: openpublica-com-document
- name: Meeting
  property_count: 14
  slug: openpublica-com-meeting
- name: Operations
  property_count: 4
  slug: openpublica-com-operations
- name: TopicActivity
  property_count: 6
  slug: openpublica-com-topic-activity
- name: TopicCityActivity
  property_count: 6
  slug: openpublica-com-topic-city-activity
- name: TopicProposition
  property_count: 13
  slug: openpublica-com-topic-proposition
jsonld:
- class_count: 17
  name: Openpublica Com Context
  property_count: 74
  slug: openpublica-com-context
layout: provider
modified: '2026-11-19'
name: Open Publica
nav: Providers
network: true
overview: 'Open Publica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Corpus API, Documents API, Governments API, and 1 more. Tagged areas include Open Publica, Civic Tech, Transparency, Meetings, and Summary.


  The Open Publica catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Publica''s developer surface includes documentation, API reference, getting-started guide, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Open Publica API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 9
  slug: openpublica-com-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    base: 39.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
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
  name: Open Publica Domain Security
  slug: openpublica-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openpublica-com
tags:
- Open Publica
- Civic Tech
- Transparency
- Meetings
- Summary
website: https://openpublica.com/
---
