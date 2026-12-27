---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Crossref Agentic Access
  operation_count: 18
  slug: crossref-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: The Agency API from Crossref — 1 operation(s) for agency.
  name: Crossref Agency API
  phrasing_intents:
  - id: getWorksByDoiAgency
    intent: Find the agency behind a DOI
    question: Which agency is responsible for a given DOI?
  phrasing_ops: 1
  slug: crossref-agency-api
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: Endpoints that expose funder related data
  name: Crossref Funders API
  phrasing_intents:
  - id: getFundersByIdWorks
    intent: List works funded by a funder
    question: Which research articles were funded by a particular grant agency?
  - id: getFundersById
    intent: Get metadata for a funder and its suborgs
    question: What is the official name and location of a funder?
  - id: getFunders
    intent: Search the funder registry
    question: Which research funders are located in Spain?
  phrasing_ops: 3
  slug: crossref-funders-api
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: Endpoints that expose journal related data
  name: Crossref Journals API
  phrasing_intents:
  - id: getJournals
    intent: Search journals in the Crossref database
    question: How do I find journals about a particular subject?
  - id: getJournalsByIssn
    intent: Get a journal by ISSN
    question: What does Crossref know about a journal with a given ISSN?
  - id: getJournalsByIssnWorks
    intent: List works published in a journal
    question: Which works have been published in a journal?
  phrasing_ops: 3
  slug: crossref-journals-api
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: Endpoints that expose license related data
  name: Crossref Licenses API
  phrasing_intents:
  - id: getLicenses
    intent: List licenses from works
    question: What licenses are used in works by a given author?
  phrasing_ops: 1
  slug: crossref-licenses-api
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: Endpoints that expose member related data
  name: Crossref Members API
  phrasing_intents:
  - id: getMembersByIdWorks
    intent: List works deposited by a member
    question: Which works has a publisher deposited with Crossref?
  - id: getMembersById
    intent: Get a member's metadata
    question: What is the name and current DOI count of a publisher member?
  - id: getMembers
    intent: List Crossref members
    question: Who are the publishers and funders in Crossref?
  phrasing_ops: 3
  slug: crossref-members-api
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: Endpoints that expose prefix related data
  name: Crossref Prefixes API
  phrasing_intents:
  - id: getPrefixesByPrefixWorks
    intent: List works for a DOI prefix
    question: Which works are published under a given DOI prefix?
  - id: getPrefixesByPrefix
    intent: Get metadata for a DOI prefix
    question: What does a DOI prefix represent?
  phrasing_ops: 2
  slug: crossref-prefixes-api
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: Endpoints that expose type related data
  name: Crossref Types API
  phrasing_intents:
  - id: getTypesById
    intent: Look up a work type
    question: What does a particular work type like monograph mean?
  - id: getTypes
    intent: List valid work types
    question: What work types does Crossref recognize?
  - id: getTypesByIdWorks
    intent: List works of a given type
    question: Which works are classified as a given type?
  phrasing_ops: 3
  slug: crossref-types-api
- baseURL: https://api.crossref.org
  baseurl_source: declared
  description: Endpoints that expose works related data
  name: Crossref Works API
  phrasing_intents:
  - id: getMembersByIdWorks
    intent: List works deposited by a member
    question: Which works has a particular publisher deposited in Crossref?
  - id: getPrefixesByPrefixWorks
    intent: List works for a DOI prefix
    question: What works are registered under a given DOI prefix?
  - id: getFundersByIdWorks
    intent: List works funded by a grant agency
    question: Which works were funded by a specific grant agency?
  - id: getWorksByDoi
    intent: Look up a work by DOI
    question: How do I get the full metadata for a scholarly work by its DOI?
  - id: getTypesByIdWorks
    intent: List works of a given type
    question: Which works are classified as conference papers?
  - id: getWorks
    intent: List all works
    question: What works are in the Crossref database overall?
  - id: getWorksByDoiAgency
    intent: Find the agency that registered a DOI
    question: Which registration agency holds a particular DOI?
  - id: getJournalsByIssnWorks
    intent: List works published in a journal
    question: Which works are in a particular journal?
  phrasing_ops: 8
  slug: crossref-works-api
artifact_total: 28
collections:
- collection_type: open
  name: Crossref Agency API
  slug: open-crossref-agency-api
- collection_type: open
  name: Crossref Agency Funders API
  slug: open-crossref-funders-api
- collection_type: open
  name: Crossref Agency Journals API
  slug: open-crossref-journals-api
- collection_type: open
  name: Crossref Agency Licenses API
  slug: open-crossref-licenses-api
- collection_type: open
  name: Crossref Agency Members API
  slug: open-crossref-members-api
- collection_type: open
  name: Crossref Agency Prefixes API
  slug: open-crossref-prefixes-api
- collection_type: open
  name: Crossref Agency Types API
  slug: open-crossref-types-api
- collection_type: open
  name: Crossref Agency Works API
  slug: open-crossref-works-api
- collection_type: open
  name: Crossref
  slug: open-crossref
common:
- group: design
  href: https://artifacts.apis.io/crossref/rules/crossref-rules.yml
  title: ''
  type: Spectral
  url: rules/crossref-rules.yml
- group: design
  href: https://artifacts.apis.io/crossref/rules/crossref-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/crossref-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/crossref/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crossref/data-model/crossref-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crossref-data-model.yml
- group: auth
  href: https://artifacts.apis.io/crossref/security/crossref-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/crossref-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/crossref/errors/crossref-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crossref-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crossref/conformance/crossref-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crossref-conformance.yml
- group: other
  href: https://artifacts.apis.io/crossref/overlays/crossref-agency-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crossref-agency-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crossref/hosts/crossref-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crossref-hosts.yml
- group: other
  href: https://artifacts.apis.io/crossref/vendors/crossref-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crossref-vendors.yml
- group: build
  href: https://artifacts.apis.io/crossref/packages/crossref-packages.yml
  title: ''
  type: SDKs
  url: packages/crossref-packages.yml
- group: build
  href: https://artifacts.apis.io/crossref/packages/crossref-packages.yml
  title: ''
  type: Packages
  url: packages/crossref-packages.yml
- group: commercial
  href: https://artifacts.apis.io/crossref/plans/crossref-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crossref-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crossref/rate-limits/crossref-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crossref-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crossref/finops/crossref-finops.yml
  title: ''
  type: FinOps
  url: finops/crossref-finops.yml
- group: other
  href: https://artifacts.apis.io/crossref/capabilities/crossref-capability-edges.yml
  title: Crossref Business Capability Map
  type: CapabilityMap
  url: capabilities/crossref-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crossref/agentic-access/crossref-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crossref-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/crossref/security/crossref-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crossref-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crossref/security/crossref-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crossref-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crossref
- group: design
  href: https://artifacts.apis.io/crossref/vocabulary/crossref-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crossref-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crossref/json-ld/crossref-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crossref-context.jsonld
- group: docs
  href: https://artifacts.apis.io/crossref/json-schema/crossref-work-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/crossref-work-schema.json
- group: company
  title: ''
  type: Website
  url: https://www.crossref.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.crossref.org/documentation/
- group: docs
  title: ''
  type: APIDocumentation
  url: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- group: company
  title: ''
  type: Blog
  url: https://www.crossref.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CrossRef
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crossref.org/
- group: operate
  title: ''
  type: Community
  url: https://community.crossref.org/
coverage:
  checked: '2026-12-08'
  detail: The provider's REST API documentation is HTML only and does not publish an OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-07-02'
description: Crossref is a non-profit organization that provides digital infrastructure for scholarly communications. Best known for Digital Object Identifier (DOI) registration, Crossref also operates a public REST API offering searchable, filterable access to metadata for tens of millions of scholarly works, journals, members, funders, prefixes, types, licenses, and DOI registration agency information. The Crossref REST API supports free-form queries, field queries, filters, facets, deep-paging cursors, and selection of specific elements, and is used by reference managers, repositories, discovery layers, and analytics platforms.
finops:
- has_sources: false
  method: generated
  name: Crossref Finops
  primary_unit: request
  service_category: API
  slug: crossref-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crossref.png
json_schemas:
- name: Crossref Work
  property_count: 38
  slug: crossref-work
jsonld:
- class_count: 36
  name: Crossref Context
  property_count: 12
  slug: crossref-context
layout: provider
modified: '2026-05-19'
name: Crossref
nav: Providers
network: true
overview: 'Crossref publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agency API, Funders API, Journals API, and 5 more. Tagged areas include Citations, DOI, Funders, Identifiers, and Journals.


  The Crossref catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Crossref''s developer surface includes documentation, engineering blog, and 28 more developer resources.'
plans:
- name: Crossref Plans Pricing
  plan_count: 3
  slug: crossref-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Crossref Rate Limits
  slug: crossref-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Crossref — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: crossref-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Crossref API Rules
  rule_count: 6
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 1
  slug: crossref-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 18.4
      score: 18.0
      weight: 0.15
    base: 38.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.4
    catalog_earned_first_party: 0.0
    catalog_gap: 46.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 58.3
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/crossref/crossref-2026-06-20T175248.png
security:
- kind: domain-security
  name: Crossref Domain Security
  slug: crossref-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Crossref Vulnerability Disclosure
  slug: crossref-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: works
  slug: crossref-works-skill
  url: https://artifacts.apis.io/crossref/skills/crossref-works-skill.md
slug: crossref
tags:
- Citations
- DOI
- Funders
- Identifiers
- Journals
- Licenses
- Members
- Metadata
- Open Access
- ORCID
- Prefixes
- Publishers
- Reference Linking
- ROR
- Scholarly
- Research Data
- OAI-PMH
- Scholarly Publishing
website: https://www.crossref.org/
---
