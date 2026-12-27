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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Project management and knowledge platform API (documentation at https://docs.ones.com/)
  name: ONES API
  slug: ones-api
- baseURL: https://your-app.ngrok.io
  baseurl_source: declared
  description: 'ONES.com API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: ONES.com API
  slug: ones-com-api
artifact_total: 14
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ones.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ones.com/trust/privacy
- group: commercial
  href: https://artifacts.apis.io/ones-com/plans/ones-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ones-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ones-com/rules/ones-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ones-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ones-com/json-ld/ones-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ones-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ones-com/vocabulary/ones-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ones-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ones-com/data-model/ones-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ones-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ones.com/trust
- group: auth
  href: https://artifacts.apis.io/ones-com/security/ones-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ones-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ones-com/conformance/ones-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ones-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ones-com/llms/ones-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ones-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ones-com/well-known/ones-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ones-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ones-com/well-known/ones-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ones-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ones-com/hosts/ones-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ones-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ones-com/vendors/ones-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ones-com-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://ones.com/roadmap
- group: start
  title: ''
  type: Login
  url: https://ones.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ones.com/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ones.com/developer/guide/getting-started/
- group: auth
  href: https://artifacts.apis.io/ones-com/security/ones-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ones-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ones-com/security/ones-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ones-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ones-com/security/ones-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ones-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ones.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ones.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ones.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://ones.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ONES-com
coverage:
  checked: '2026-11-19'
  detail: Documentation is public at https://docs.ones.com/ but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL spec could be found.
  evidence:
  - status: 200 (HTML page, not a spec)
    url: https://docs.ones.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: ONES.com provides an AI‑native enterprise project and knowledge management platform. It offers on‑premises, SaaS and air‑gapped deployments, enabling teams to plan, track, and automate work across software development, project management, and knowledge bases. The solution includes features such as AI‑assisted writing, Gantt charts, Kanban boards, test case management, and integration with Atlassian tools. It targets enterprises seeking AI‑enhanced productivity and compliance, with SOC 2 and GDPR certifications.
image: https://ones.com/og/ones_homepage_hero.png
json_schemas:
- name: DeleteHostedAbilityStorageAppidEntityDataResponse
  property_count: 5
  slug: ones-com-delete-hosted-ability-storage-appid-entity-data-response
- name: PostHostedAbilityStorageAppidEntityDataCountResponse
  property_count: 5
  slug: ones-com-post-hosted-ability-storage-appid-entity-data-count-response
- name: PostHostedAbilityStorageAppidObjectGetDownloadPreSignedUrlRe
  property_count: 3
  slug: ones-com-post-hosted-ability-storage-appid-object-get-download-pre-signed-url-re
- name: PostHostedAbilityStorageAppidObjectGetMetadataResponse
  property_count: 6
  slug: ones-com-post-hosted-ability-storage-appid-object-get-metadata-response
- name: PostHostedAbilityStorageAppidObjectGetUploadPolicyInfoRespon
  property_count: 7
  slug: ones-com-post-hosted-ability-storage-appid-object-get-upload-policy-info-respon
- name: PostHostedTokenIntrospectResponse
  property_count: 9
  slug: ones-com-post-hosted-token-introspect-response
jsonld:
- class_count: 16
  name: Ones Com Context
  property_count: 22
  slug: ones-com-context
layout: provider
modified: '2026-11-19'
name: ONES.com
nav: Providers
network: true
overview: 'ONES.com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Project Management, Knowledge Management, and Enterprise.


  The ONES.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ONES.com''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: ONES.com Plans Pricing
  plan_count: 5
  slug: ones-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ONES.com API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: ones-com-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    base: 38.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 12.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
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
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ONES.com Domain Security
  slug: ones-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ONES.com Vulnerability Disclosure
  slug: ones-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ONES.com Trust Center
  slug: ones-com-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, GDPR
slug: ones-com
tags:
- Company
- Artificial Intelligence
- Project Management
- Knowledge Management
- Enterprise
website: https://ones.com/
---
