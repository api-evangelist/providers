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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 8
asyncapis:
- description: ''
  name: Fit2Cloud Webhooks
  slug: fit2cloud-webhooks
common:
- group: design
  href: https://artifacts.apis.io/fit2cloud/asyncapi/fit2cloud-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fit2cloud-webhooks.yml
- group: build
  href: https://artifacts.apis.io/fit2cloud/cli/fit2cloud-cli.yml
  title: ''
  type: CLI
  url: cli/fit2cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/fit2cloud/changelog/fit2cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fit2cloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/fit2cloud/authentication/fit2cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fit2cloud-authentication.yml
- group: agent
  href: https://artifacts.apis.io/fit2cloud/llms/fit2cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fit2cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/fit2cloud/hosts/fit2cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fit2cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/fit2cloud/vendors/fit2cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fit2cloud-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fit2cloud.com/ai-gateway/quick_start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fit2cloud
- group: auth
  href: https://artifacts.apis.io/fit2cloud/security/fit2cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fit2cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fit2cloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fit2cloud.com
- group: company
  title: ''
  type: Blog
  url: https://blog.fit2cloud.com
- group: operate
  title: ''
  type: Support
  url: https://support.fit2cloud.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fit2cloud.com/legal/privacy-policy.html
coverage:
  checked: '2026-12-02'
  detail: Documentation is rendered via Docusaurus and provides only HTML with a Swagger UI link, no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.fit2cloud.com/1panel/v1/dev-manual/api-manual
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Fit2cloud (飞致云) is a Chinese open‑source software company providing a suite of cloud‑native products such as 1Panel, JumpServer, MaxKB, DataEase, SQLBot, MeterSphere, Halo, and Cordys. It focuses on modern open‑source platforms for infrastructure management, AI‑driven knowledge bases, business intelligence, continuous testing, and low‑code development, serving millions of users and thousands of enterprise customers across industries.
image: https://fit2cloud.com/images/products.png
json_schemas:
- name: PostApiV1AuthenticationAuthRequest
  property_count: 2
  slug: fit2cloud-post-api-v1-authentication-auth-request
- name: PostApiV1AuthenticationAuthRequest2
  property_count: 2
  slug: fit2cloud-post-api-v1-authentication-auth-request2
- name: PostApiV1AuthenticationAuthResponse
  property_count: 1
  slug: fit2cloud-post-api-v1-authentication-auth-response
jsonld:
- class_count: 3
  name: Fit2Cloud Context
  property_count: 3
  slug: fit2cloud-context
layout: provider
modified: '2026-12-02'
name: Fit2cloud
nav: Providers
network: true
overview: 'Fit2cloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Open Source, Infrastructure, Artificial Intelligence, and Enterprise.


  The Fit2cloud catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fit2cloud''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, engineering blog, support, and 8 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Fit2cloud API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: fit2cloud-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 29.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 29.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fit2cloud Authentication
  slug: fit2cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fit2cloud Domain Security
  slug: fit2cloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fit2cloud
tags:
- Cloud
- Open Source
- Infrastructure
- Artificial Intelligence
- Enterprise
website: https://www.fit2cloud.com
---
