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
    event_surface_described: false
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for OceanBase Cloud database services as documented on the OceanBase Docs site.
  name: OceanBase Cloud API
  slug: oceanbase-cloud-api
- description: 'OceanBase API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: OceanBase API
  slug: oceanbase-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/oceanbase/rules/oceanbase-rules.yml
  title: ''
  type: Spectral
  url: rules/oceanbase-rules.yml
- group: design
  href: https://artifacts.apis.io/oceanbase/json-ld/oceanbase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oceanbase-context.jsonld
- group: design
  href: https://artifacts.apis.io/oceanbase/vocabulary/oceanbase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oceanbase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oceanbase/data-model/oceanbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oceanbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/oceanbase/conformance/oceanbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oceanbase-conformance.yml
- group: other
  href: https://artifacts.apis.io/oceanbase/hosts/oceanbase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oceanbase-hosts.yml
- group: other
  href: https://artifacts.apis.io/oceanbase/vendors/oceanbase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oceanbase-vendors.yml
- group: build
  href: https://artifacts.apis.io/oceanbase/packages/oceanbase-packages.yml
  title: ''
  type: SDKs
  url: packages/oceanbase-packages.yml
- group: build
  href: https://artifacts.apis.io/oceanbase/packages/oceanbase-packages.yml
  title: ''
  type: Packages
  url: packages/oceanbase-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oceanbase
- group: auth
  href: https://artifacts.apis.io/oceanbase/security/oceanbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oceanbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oceanbase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oceanbase.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oceanbase.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://en.oceanbase.com/quickstart
- group: company
  title: ''
  type: Blog
  url: https://en.oceanbase.com/blog
- group: operate
  title: ''
  type: Support
  url: https://en.oceanbase.com/contactus
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.oceanbase.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://en.oceanbase.com/terms-of-service
coverage:
  checked: '2026-11-16'
  detail: Documentation site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.oceanbase.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: OceanBase provides a unified distributed database platform designed for AI-era workloads, offering both cloud and on‑premise deployments. It supports transactional, analytical, and real‑time AI data processing, with open‑source community editions and enterprise solutions. The platform emphasizes high availability, multi‑cloud flexibility, and scalability for mission‑critical applications across industries.
image: https://mdn.alipayobjects.com/huamei_22khvb/afts/img/A*OSPzQ6GUQF4AAAAAQHAAAAgAeiGDAQ/original
json_schemas:
- name: PostRequest
  property_count: 5
  slug: oceanbase-post-request
jsonld:
- class_count: 1
  name: Oceanbase Context
  property_count: 5
  slug: oceanbase-context
layout: provider
modified: '2026-11-15'
name: OceanBase
nav: Providers
network: true
overview: 'OceanBase is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Distributed Database, Cloud Database, Open Source Database, AI Native Search, and Real-Time Analytics.


  The OceanBase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OceanBase''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, and 14 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: OceanBase API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: oceanbase-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 21.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OceanBase Domain Security
  slug: oceanbase-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: oceanbase
tags:
- Distributed Database
- Cloud Database
- Open Source Database
- AI Native Search
- Real-Time Analytics
- Mission-Critical Transactions
website: https://oceanbase.com/
---
