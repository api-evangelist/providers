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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LensHub provides a platform that centralizes enterprise knowledge across tools like Slack, Jira, GitHub, Notion, and more. The API reference is documented at the Permissions page.
  name: LensHub API
  slug: lenshub-api
- description: 'LensHub API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LensHub API
  slug: lenshub-ai-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/lenshub-ai/rules/lenshub-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lenshub-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lenshub-ai/json-ld/lenshub-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lenshub-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lenshub-ai/vocabulary/lenshub-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lenshub-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lenshub-ai/data-model/lenshub-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lenshub-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lenshub-ai/changelog/lenshub-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lenshub-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/lenshub-ai/conformance/lenshub-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lenshub-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lenshub-ai/well-known/lenshub-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenshub-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/lenshub-ai/well-known/lenshub-ai-lenshub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenshub-ai-lenshub-security.txt
- group: auth
  href: https://artifacts.apis.io/lenshub-ai/well-known/lenshub-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lenshub-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/lenshub-ai/well-known/lenshub-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lenshub-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lenshub-ai/hosts/lenshub-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lenshub-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lenshub.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.lenshub.ai/status
- group: auth
  title: ''
  type: Security
  url: https://www.lenshub.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lenshub.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.lenshub.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.lenshub.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lenshub.ai/docs/reference/permissions
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lenshub.ai/docs/get-started/quickstart-self-hosted
- group: auth
  href: https://artifacts.apis.io/lenshub-ai/security/lenshub-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lenshub-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lenshub-ai/security/lenshub-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenshub-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lenshub.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lenshub.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.lenshub.ai/blog
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.lenshub.ai/openapi.json
  - status: 404
    url: https://lenshub.ai/openapi.json
  - status: 308
    url: https://app.lenshub.ai/openapi.json
  - status: 404
    url: https://dev.lenshub.ai/openapi.json
  - status: 200
    url: https://docs.lenshub.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LensHub provides a platform that centralizes enterprise knowledge across tools like Slack, Jira, GitHub, Notion, and more, enabling AI agents to access, remember, and act on company information. Launched in early 2026, it offers self‑hosted and managed cloud deployments, with connectors for popular services and robust security controls. The solution aims to eliminate knowledge silos, improve operational efficiency, and empower teams with AI‑driven insights.
image: https://www.lenshub.ai/opengraph-image.png?f11ade5162a0745c
json_schemas:
- name: GetApiOrgsCurrentAuditLogResponse
  property_count: 9
  slug: lenshub-ai-get-api-orgs-current-audit-log-response
- name: PostApiAppsRequest
  property_count: 6
  slug: lenshub-ai-post-api-apps-request
- name: PostApiAppsResponse
  property_count: 5
  slug: lenshub-ai-post-api-apps-response
- name: PostApiAppsSlugDeployRequest
  property_count: 6
  slug: lenshub-ai-post-api-apps-slug-deploy-request
- name: PostApiAppsSlugDeployResponse
  property_count: 5
  slug: lenshub-ai-post-api-apps-slug-deploy-response
jsonld:
- class_count: 5
  name: Lenshub Ai Context
  property_count: 21
  slug: lenshub-ai-context
layout: provider
modified: '2026-11-15'
name: LensHub
nav: Providers
network: true
overview: 'LensHub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Knowledge Management, Enterprise Software, Integration, and Automation.


  The LensHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LensHub''s developer surface includes changelog, API reference, getting-started guide, documentation, engineering blog, and 19 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: LensHub API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: lenshub-ai-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 32.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 30.2
    discoverability: 67.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lenshub-ai/lenshub-ai-2026-12-08T224409.png
security:
- kind: domain-security
  name: LensHub Domain Security
  slug: lenshub-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LensHub Vulnerability Disclosure
  slug: lenshub-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lenshub-ai
tags:
- Artificial Intelligence
- Knowledge Management
- Enterprise Software
- Integration
- Automation
website: https://www.lenshub.ai/
---
