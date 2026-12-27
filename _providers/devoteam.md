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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  title: ''
  type: Security
  url: https://www.devoteam.com/microsoft/security/
- group: other
  href: https://artifacts.apis.io/devoteam/hosts/devoteam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/devoteam-hosts.yml
- group: build
  href: https://artifacts.apis.io/devoteam/packages/devoteam-packages.yml
  title: ''
  type: SDKs
  url: packages/devoteam-packages.yml
- group: build
  href: https://artifacts.apis.io/devoteam/packages/devoteam-packages.yml
  title: ''
  type: Packages
  url: packages/devoteam-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.devoteam.com/legal-notice/
- group: auth
  href: https://artifacts.apis.io/devoteam/security/devoteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devoteam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devoteam.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/devoteam
coverage:
  checked: '2026-11-24'
  detail: 'Devoteam is an IT services consultancy: api.devoteam.com does not resolve, the pre-flight found no OpenAPI/AsyncAPI/GraphQL on devoteam.com, www.devoteam.com or training.devoteam.com, and its GitHub org holds only IaC/CI templates and demo code, not a product API.'
  evidence:
  - status: 0
    url: https://api.devoteam.com/
  - status: 200
    url: https://github.com/devoteam
  - status: 403
    url: https://www.devoteam.com/mcp
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Devoteam is a European technology consulting firm ("Creative tech for Better Change") delivering cloud, data, AI, cybersecurity and digital transformation services as a partner of Google Cloud, AWS, Microsoft, ServiceNow and Salesforce. It runs no public developer program or product API; its public GitHub organization (github.com/devoteam) publishes infrastructure-as-code, CI/CD templates and accelerator samples rather than an API contract.
image: https://www.devoteam.com/wp-content/uploads/2024/08/RedBrain-Previewimage.jpg
layout: provider
modified: '2026-11-24'
name: Devoteam
nav: Providers
network: true
overview: Devoteam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Cloud, Digital Transformation, and Cybersecurity.
random_paper: 13
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Devoteam Domain Security
  slug: devoteam-domain-security
  summary_line: TLSv1.3 · DMARC
slug: devoteam
tags:
- Company
- Consulting
- Cloud
- Digital Transformation
- Cybersecurity
- Data
- Artificial Intelligence
website: https://devoteam.com/
---
