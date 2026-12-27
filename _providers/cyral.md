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
  - '{''url'': ''https://www.cyral.com/'', ''status'': 302, ''note'': ''declared website redirects to https://www.varonis.com/platform/database-activity-monitoring — a different registrable domain (cyral.com -> varonis.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.cyral.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cyralinc
- group: docs
  title: ''
  type: Documentation
  url: https://registry.terraform.io/providers/cyralinc/cyral/latest/docs
- group: build
  href: https://artifacts.apis.io/cyral/packages/cyral-packages.yml
  title: ''
  type: Packages
  url: packages/cyral-packages.yml
- group: build
  href: https://artifacts.apis.io/cyral/packages/cyral-packages.yml
  title: ''
  type: SDKs
  url: packages/cyral-packages.yml
- group: auth
  href: https://artifacts.apis.io/cyral/authentication/cyral-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyral-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cyral/changelog/cyral-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyral-changelog.yml
- group: design
  href: https://artifacts.apis.io/cyral/lifecycle/cyral-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyral-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyral/conformance/cyral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyral-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cyral/security/cyral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyral-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cyral/llms/cyral-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyral-llms.txt
created: '2026-07-17'
description: 'Cyral is a data security and governance platform (founded 2018, Milpitas CA; acquired by Varonis in March 2025) that provides an agentless, stateless data-layer sidecar for monitoring and governing access to data repositories such as Snowflake, PostgreSQL, MySQL, MongoDB, Amazon S3, Kafka, and Oracle. Cyral was built API-first: its Control Plane exposes a REST API secured with OAuth2 client-credentials, fully automatable through the official Cyral Terraform provider (cyralinc/cyral) and supporting Terraform modules for AWS, Azure, and Okta. Following the Varonis acquisition, cyral.com now redirects to Varonis'' Database Activity Monitoring product, but the first-party developer tooling remains published on the cyralinc GitHub organization and the Terraform Registry.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cyral.png
layout: provider
modified: '2026-07-18'
name: Cyral
nav: Providers
network: true
overview: 'Cyral is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Data Security, Database Activity Monitoring, and Data Governance.


  Cyral''s developer surface includes documentation, authentication, changelog, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 13.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 13.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyral/cyral-2026-07-25T211100.png
security:
- kind: authentication
  name: Cyral Authentication
  slug: cyral-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Cyral Domain Security
  slug: cyral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cyral
tags:
- Company
- Cybersecurity
- Data Security
- Database Activity Monitoring
- Data Governance
- Access Control
- Terraform
- SCIM
- OAuth
- Authentication
website: https://www.cyral.com/
---
