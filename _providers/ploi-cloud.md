---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ploi.cloud
  baseurl_source: declared
  description: 'Ploi Cloud API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Ploi Cloud API
  slug: ploi-cloud-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/ploi-cloud/plans/ploi-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ploi-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ploi-cloud/rules/ploi-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/ploi-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/ploi-cloud/json-ld/ploi-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ploi-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/ploi-cloud/vocabulary/ploi-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ploi-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ploi-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ploi-cloud/data-model/ploi-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ploi-cloud-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ploi-cloud/changelog/ploi-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ploi-cloud-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ploi-cloud/authentication/ploi-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ploi-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/ploi-cloud/conformance/ploi-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ploi-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ploi-cloud/llms/ploi-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ploi-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/ploi-cloud/well-known/ploi-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ploi-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/ploi-cloud/hosts/ploi-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ploi-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/ploi-cloud/vendors/ploi-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ploi-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/ploi-cloud/packages/ploi-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/ploi-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/ploi-cloud/packages/ploi-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/ploi-cloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ploi.cloud/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ploi.cloud
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ploi.cloud/privacy
- group: start
  title: ''
  type: Login
  url: https://ploi.cloud/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ploicloud
- group: docs
  title: ''
  type: Documentation
  url: https://ploi.cloud/documentation
- group: operate
  title: ''
  type: ChangeLog
  url: https://ploi.cloud/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://ploi.cloud/documentation/getting-started
- group: auth
  href: https://artifacts.apis.io/ploi-cloud/security/ploi-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ploi-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ploi.cloud/
- group: company
  title: ''
  type: About
  url: https://ploi.cloud/about
- group: commercial
  title: ''
  type: Pricing
  url: https://ploi.cloud/pricing
- group: company
  title: ''
  type: Blog
  url: https://ploi.cloud/blog
- group: auth
  title: ''
  type: Security
  url: https://ploi.cloud/security
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI or other machine‑readable contract was found; probing common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://ploi.cloud/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Ploi Cloud provides European cloud hosting with GDPR‑compliant infrastructure, offering lightning‑fast deployments and robust security. Their platform ensures data stays within Europe, protected by the world’s strongest privacy laws, and targets developers seeking reliable, low‑latency cloud services. The company emphasizes privacy, performance, and a developer‑friendly experience across its suite of hosting solutions.
image: https://ploi.cloud/images/og.jpg
json_schemas:
- name: GetApiV1Teams1ExportYamlResponse
  property_count: 11
  slug: ploi-cloud-get-api-v1-teams1-export-yaml-response
- name: PatchApiV1ApplicationsIdResponse
  property_count: 11
  slug: ploi-cloud-patch-api-v1-applications-id-response
- name: PostApiV1ApplicationsIdSourceResponse
  property_count: 5
  slug: ploi-cloud-post-api-v1-applications-id-source-response
- name: PostApiV1InfrastructureApplyResponse
  property_count: 11
  slug: ploi-cloud-post-api-v1-infrastructure-apply-response
- name: PostApiV1ToolsScreenshotHtmlRequest
  property_count: 3
  slug: ploi-cloud-post-api-v1-tools-screenshot-html-request
- name: PostApiV1ToolsScreenshotUrlRequest
  property_count: 4
  slug: ploi-cloud-post-api-v1-tools-screenshot-url-request
jsonld:
- class_count: 15
  name: Ploi Cloud Context
  property_count: 27
  slug: ploi-cloud-context
layout: provider
modified: '2026-11-21'
name: Ploi Cloud
nav: Providers
network: true
overview: 'Ploi Cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Hosting, GDPR, European, and Developers.


  The Ploi Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ploi Cloud''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Ploi Cloud Plans Pricing
  plan_count: 3
  slug: ploi-cloud-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Ploi Cloud API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: ploi-cloud-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 44.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.6
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ploi Cloud Authentication
  slug: ploi-cloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ploi Cloud Domain Security
  slug: ploi-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ploi-cloud
tags:
- Cloud
- Hosting
- GDPR
- European
- Developers
website: https://ploi.cloud/
---
