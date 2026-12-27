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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WFH Alert Agentic Access
  operation_count: 3
  slug: wfhalert-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://www.wfhalert.com/api
  baseurl_source: declared
  description: The Health API from WFH Alert — 1 operation(s) for health.
  name: WFH Alert Health API
  slug: wfhalert-com-health-api
- baseURL: https://www.wfhalert.com/api
  baseurl_source: declared
  description: The Integrations API from WFH Alert — 1 operation(s) for integrations.
  name: WFH Alert Integrations API
  slug: wfhalert-com-integrations-api
- baseURL: https://www.wfhalert.com/api
  baseurl_source: declared
  description: The Jobs API from WFH Alert — 1 operation(s) for jobs.
  name: WFH Alert Jobs API
  slug: wfhalert-com-jobs-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/wfhalert-com/capabilities/wfhalert-com-capability-edges.yml
  title: WFH Alert Business Capability Map
  type: CapabilityMap
  url: capabilities/wfhalert-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wfhalert-com/agentic-access/wfhalert-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wfhalert-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wfhalert-com/rules/wfhalert-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wfhalert-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wfhalert-com/json-ld/wfhalert-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wfhalert-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wfhalert-com/vocabulary/wfhalert-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wfhalert-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wfhalert-com/data-model/wfhalert-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wfhalert-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wfhalert-com/errors/wfhalert-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wfhalert-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wfhalert-com/conformance/wfhalert-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wfhalert-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wfhalert-com/llms/wfhalert-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wfhalert-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wfhalert-com/hosts/wfhalert-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wfhalert-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wfhalert-com/vendors/wfhalert-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wfhalert-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wfhalert.com/p/work-setup-among-remote
- group: auth
  href: https://artifacts.apis.io/wfhalert-com/security/wfhalert-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wfhalert-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wfhalert.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.wfhalert.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.wfhalert.com/api/openapi.yaml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wfhalert.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wfhalert.com/privacy-policy
created: '2026-11-16'
description: WFH Alert provides a daily curated email service that delivers manually reviewed remote job listings, focusing on entry‑level, work‑from‑home opportunities. The team screens each posting to ensure legitimacy, requiring little or no experience and no degree, and primarily serves U.S. applicants while also offering some international roles. By filtering out scams and hybrid positions, WFH Alert helps job seekers find practical remote work such as data entry, customer service, administration, and scheduling.
image: https://media.beehiiv.com/cdn-cgi/image/fit=scale-down,format=auto,onerror=redirect,quality=80/uploads/publication/thumbnail/397d5850-5473-4e7b-a968-8166e6f53add/landscape_Thumbnail_Preview_1200x630.jpg?v=1794839853
json_schemas:
- name: Health
  property_count: 7
  slug: wfhalert-com-health
- name: Job
  property_count: 5
  slug: wfhalert-com-job
- name: JobsPage
  property_count: 2
  slug: wfhalert-com-jobs-page
jsonld:
- class_count: 4
  name: Wfhalert Com Context
  property_count: 15
  slug: wfhalert-com-context
layout: provider
modified: '2026-11-16'
name: WFH Alert
nav: Providers
network: true
overview: 'WFH Alert publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Integrations API, and Jobs API. Tagged areas include Remote Jobs, Job Alerts, Entry-Level, Data Entry, and Customer Service.


  The WFH Alert catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WFH Alert''s developer surface includes getting-started guide, documentation, API reference, and 15 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: WFH Alert API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: wfhalert-com-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 37.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.68
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: WFH Alert Domain Security
  slug: wfhalert-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wfhalert-com
tags:
- Remote Jobs
- Job Alerts
- Entry-Level
- Data Entry
- Customer Service
website: https://www.wfhalert.com
---
