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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API to sync a company's careers website with its Recruit account.
  name: Careers API
  slug: careers-api
- description: DeepCure API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: DeepCure API
  slug: deepcure-api
artifact_total: 12
asyncapis:
- description: ''
  name: Deepcure Webhooks
  slug: deepcure-webhooks
common:
- group: other
  href: https://artifacts.apis.io/deepcure/capabilities/deepcure-capability-edges.yml
  title: DeepCure Business Capability Map
  type: CapabilityMap
  url: capabilities/deepcure-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/deepcure/rules/deepcure-rules.yml
  title: ''
  type: Spectral
  url: rules/deepcure-rules.yml
- group: design
  href: https://artifacts.apis.io/deepcure/json-ld/deepcure-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepcure-context.jsonld
- group: design
  href: https://artifacts.apis.io/deepcure/vocabulary/deepcure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepcure-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deepcure/asyncapi/deepcure-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deepcure-webhooks.yml
- group: design
  href: https://artifacts.apis.io/deepcure/data-model/deepcure-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepcure-data-model.yml
- group: operate
  href: https://artifacts.apis.io/deepcure/changelog/deepcure-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deepcure-changelog.yml
- group: design
  href: https://artifacts.apis.io/deepcure/conformance/deepcure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepcure-conformance.yml
- group: other
  href: https://artifacts.apis.io/deepcure/hosts/deepcure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepcure-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepcure/vendors/deepcure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepcure-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://deepcure.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.comeet.com/reference/getting-started-comeet-customers
- group: docs
  title: ''
  type: Documentation
  url: https://developers.comeet.com/
- group: auth
  href: https://artifacts.apis.io/deepcure/security/deepcure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepcure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deepcure.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.deepcure.ai/
- group: company
  title: ''
  type: Careers
  url: https://www.comeet.com/jobs/deepcure/B7.003
- group: operate
  title: ''
  type: Contact
  url: https://deepcure.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deepcure.com/privacy-statement-us
- group: other
  title: ''
  type: Disclaimer
  url: https://deepcure.com/disclaimer
coverage:
  checked: '2026-11-30'
  detail: Developer docs are served via a JavaScript-rendered ReadMe site, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.comeet.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: DeepCure is an AI‑driven biotech company focused on discovering and developing small‑molecule therapeutics for immune‑mediated diseases. Leveraging its proprietary AI platform, DeepCure designs novel drug candidates, accelerates pre‑clinical testing, and partners with leading research institutions. Recent announcements include DC‑15442, an oral STAT6 inhibitor, and DC‑9476 targeting multiple autoimmune conditions. The company aims to transform drug discovery by reducing timelines and costs while delivering innovative treatments to patients.
image: http://static1.squarespace.com/static/66a251b1eb4d1a40617e8f78/t/66f4248e034bd106ae78677f/1775772798383/DC-Web-Thumbnail.jpeg?format=1500w
json_schemas:
- name: GetAuditLogsResponse
  property_count: 10
  slug: deepcure-get-audit-logs-response
- name: PatchPositionUidRequest
  property_count: 27
  slug: deepcure-patch-position-uid-request
- name: PatchPositionUidResponse
  property_count: 30
  slug: deepcure-patch-position-uid-response
- name: PostLeadsRequest
  property_count: 23
  slug: deepcure-post-leads-request
- name: PostPositionsRequest
  property_count: 38
  slug: deepcure-post-positions-request
- name: PostPositionsUidCloneRequest
  property_count: 39
  slug: deepcure-post-positions-uid-clone-request
jsonld:
- class_count: 13
  name: Deepcure Context
  property_count: 78
  slug: deepcure-context
layout: provider
modified: '2026-11-30'
name: DeepCure
nav: Providers
network: true
overview: 'DeepCure is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Artificial Intelligence, Drug Discovery, Immunology, and Healthcare.


  The DeepCure catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  DeepCure''s developer surface includes changelog, getting-started guide, documentation, engineering blog, and 16 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: DeepCure API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 2
  slug: deepcure-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 12.1
      score: 6.1
      weight: 0.15
    base: 24.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DeepCure Domain Security
  slug: deepcure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deepcure
tags:
- Biotechnology
- Artificial Intelligence
- Drug Discovery
- Immunology
- Healthcare
website: https://deepcure.com/
---
