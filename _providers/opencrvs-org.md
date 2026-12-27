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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: OpenCRVS Agentic Access
  operation_count: 17
  slug: opencrvs-org-agentic-access
  summary_line: 17 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.opencrvs.org
  baseurl_source: declared
  description: The Attachments API from OpenCRVS — 1 operation(s) for attachments.
  name: OpenCRVS Attachments API
  slug: opencrvs-org-attachments-api
- baseURL: https://api.opencrvs.org
  baseurl_source: declared
  description: The Events API from OpenCRVS — 10 operation(s) for events.
  name: OpenCRVS Events API
  slug: opencrvs-org-events-api
- baseURL: https://api.opencrvs.org
  baseurl_source: declared
  description: The Integrations API from OpenCRVS — 1 operation(s) for integrations.
  name: OpenCRVS Integrations API
  slug: opencrvs-org-integrations-api
- baseURL: https://api.opencrvs.org
  baseurl_source: declared
  description: The Locations API from OpenCRVS — 1 operation(s) for locations.
  name: OpenCRVS Locations API
  slug: opencrvs-org-locations-api
- baseURL: https://api.opencrvs.org
  baseurl_source: declared
  description: The Search API from OpenCRVS — 1 operation(s) for search.
  name: OpenCRVS Search API
  slug: opencrvs-org-search-api
artifact_total: 15
asyncapis:
- description: ''
  name: Opencrvs Org Webhooks
  slug: opencrvs-org-webhooks
common:
- group: other
  href: https://artifacts.apis.io/opencrvs-org/capabilities/opencrvs-org-capability-edges.yml
  title: OpenCRVS Business Capability Map
  type: CapabilityMap
  url: capabilities/opencrvs-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opencrvs-org/agentic-access/opencrvs-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencrvs-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opencrvs-org/rules/opencrvs-org-rules.yml
  title: ''
  type: Spectral
  url: rules/opencrvs-org-rules.yml
- group: design
  href: https://artifacts.apis.io/opencrvs-org/json-ld/opencrvs-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opencrvs-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/opencrvs-org/vocabulary/opencrvs-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opencrvs-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opencrvs-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opencrvs-org/asyncapi/opencrvs-org-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/opencrvs-org-webhooks.yml
- group: design
  href: https://artifacts.apis.io/opencrvs-org/data-model/opencrvs-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opencrvs-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/opencrvs-org/errors/opencrvs-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opencrvs-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opencrvs-org/conformance/opencrvs-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencrvs-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencrvs-org/llms/opencrvs-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencrvs-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencrvs-org/well-known/opencrvs-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencrvs-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencrvs-org/hosts/opencrvs-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opencrvs-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/opencrvs-org/vendors/opencrvs-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opencrvs-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/opencrvs-org/packages/opencrvs-org-packages.yml
  title: ''
  type: SDKs
  url: packages/opencrvs-org-packages.yml
- group: build
  href: https://artifacts.apis.io/opencrvs-org/packages/opencrvs-org-packages.yml
  title: ''
  type: Packages
  url: packages/opencrvs-org-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opencrvs.org/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.opencrvs.org/product/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opencrvs.org/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.opencrvs.org/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.opencrvs.org/general/crvs-systems/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.opencrvs.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opencrvs
- group: auth
  href: https://artifacts.apis.io/opencrvs-org/authentication/opencrvs-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencrvs-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opencrvs-org/security/opencrvs-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencrvs-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opencrvs.org/
created: '2026-11-09'
description: OpenCRVS is a free, open‑source digital public good for civil registration. It helps governments deliver inclusive, robust and interoperable birth, death and marriage registration services, improving vital statistics and public health outcomes. The platform provides a modern, API‑first architecture that enables developers to build applications for citizens, health systems and statistical agencies, fostering transparency and efficiency in civil registration processes.
image: https://www.opencrvs.org/_astro/iKz2oVGlPLvqm-NGzzwm5yhlzGb1Sw1QQSSTif6U3Q0_2eKKkz.jpeg
json_schemas:
- name: EventDocument
  property_count: 6
  slug: opencrvs-org-event-document
- name: EventIndex
  property_count: 19
  slug: opencrvs-org-event-index
jsonld:
- class_count: 120
  name: Opencrvs Org Context
  property_count: 93
  slug: opencrvs-org-context
layout: provider
modified: '2026-11-09'
name: OpenCRVS
nav: Providers
network: true
overview: 'OpenCRVS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Attachments API, Events API, Integrations API, and 2 more. Tagged areas include Company, Open Source, Civil Registration, and Government.


  The OpenCRVS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenCRVS''s developer surface includes engineering blog, getting-started guide, API reference, authentication, and 22 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: OpenCRVS API Rules
  rule_count: 47
  severity_counts:
    error: 29
    hint: 0
    info: 10
    warn: 8
  slug: opencrvs-org-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 13.3
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 41.3
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenCRVS Authentication
  slug: opencrvs-org-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenCRVS Domain Security
  slug: opencrvs-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: opencrvs-org-create-and-list-integrations
  slug: opencrvs-org-create-and-list-integrations
  url: https://artifacts.apis.io/opencrvs-org/skills/opencrvs-org-create-and-list-integrations.md
- name: opencrvs-org-event-create-and-notify
  slug: opencrvs-org-event-create-and-notify
  url: https://artifacts.apis.io/opencrvs-org/skills/opencrvs-org-event-create-and-notify.md
slug: opencrvs-org
tags:
- Company
- Open Source
- Civil Registration
- Government
website: https://www.opencrvs.org/
---
