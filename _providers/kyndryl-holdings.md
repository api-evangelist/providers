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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kyndryl Holdings API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Kyndryl Holdings API
  slug: kyndryl-holdings-api
artifact_total: 6
asyncapis:
- description: ''
  name: Kyndryl Holdings Webhooks
  slug: kyndryl-holdings-webhooks
common:
- group: design
  href: https://artifacts.apis.io/kyndryl-holdings/rules/kyndryl-holdings-rules.yml
  title: ''
  type: Spectral
  url: rules/kyndryl-holdings-rules.yml
- group: design
  href: https://artifacts.apis.io/kyndryl-holdings/json-ld/kyndryl-holdings-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kyndryl-holdings-context.jsonld
- group: design
  href: https://artifacts.apis.io/kyndryl-holdings/vocabulary/kyndryl-holdings-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kyndryl-holdings-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kyndryl-holdings/asyncapi/kyndryl-holdings-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kyndryl-holdings-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kyndryl-holdings/data-model/kyndryl-holdings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kyndryl-holdings-data-model.yml
- group: design
  href: https://artifacts.apis.io/kyndryl-holdings/conformance/kyndryl-holdings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kyndryl-holdings-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kyndryl-holdings/llms/kyndryl-holdings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kyndryl-holdings-llms.txt
- group: other
  href: https://artifacts.apis.io/kyndryl-holdings/hosts/kyndryl-holdings-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kyndryl-holdings-hosts.yml
- group: other
  href: https://artifacts.apis.io/kyndryl-holdings/vendors/kyndryl-holdings-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kyndryl-holdings-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kyndryl.com/user-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kyndryl.com/
- group: auth
  href: https://artifacts.apis.io/kyndryl-holdings/security/kyndryl-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyndryl-holdings-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kyndryl-open-source
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kyndryl
- group: company
  title: ''
  type: Blog
  url: https://www.kyndryl.com/us/en/about-us/news
- group: company
  title: ''
  type: Website
  url: https://www.kyndryl.com/us/en
coverage:
  checked: '2026-12-23'
  detail: No public developer portal or API documentation was found on kyndryl.com.
  evidence:
  - status: 404
    url: https://www.kyndryl.com/us/en/developers
  reason: no-developer-program
  state: none
created: '2026-05-05'
description: Kyndryl Holdings is a Fortune 1000 global IT infrastructure services provider, delivering end‑to‑end solutions that enable enterprises to modernize, migrate, and manage their technology environments. The company offers consulting, managed services, cloud, security, and digital transformation expertise across a broad range of industries. Public API documentation has not yet been catalogued in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kyndryl-holdings.png
json_schemas:
- name: GetApiAuditV4RecordsResponse
  property_count: 3
  slug: kyndryl-holdings-get-api-audit-v4-records-response
jsonld:
- class_count: 1
  name: Kyndryl Holdings Context
  property_count: 3
  slug: kyndryl-holdings-context
layout: provider
modified: '2026-05-05'
name: Kyndryl Holdings
nav: Providers
network: true
overview: 'Kyndryl Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IT Services, Cloud, Consulting, Managed Service, and Enterprise.


  The Kyndryl Holdings catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kyndryl Holdings'' developer surface includes getting-started guide, documentation, engineering blog, and 13 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Kyndryl Holdings API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: kyndryl-holdings-rules
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.2
    catalog_earned_first_party: 0.0
    catalog_gap: 69.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.8
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 25.8
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 1.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyndryl-holdings/kyndryl-holdings-2026-06-20T184232.png
security:
- kind: domain-security
  name: Kyndryl Holdings Domain Security
  slug: kyndryl-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kyndryl-holdings
tags:
- IT Services
- Cloud
- Consulting
- Managed Service
- Enterprise
website: https://www.kyndryl.com/us/en
---
