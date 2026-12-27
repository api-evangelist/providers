---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 33.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Documentation site for htmldrop providing API reference and guides.
  name: htmldrop Docs API
  slug: htmldrop-docs-api
- baseURL: https://htmldrop.app
  baseurl_source: declared
  description: 'htmldrop API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: htmldrop API
  slug: htmldrop-app-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/htmldrop-app/plans/htmldrop-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/htmldrop-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/htmldrop-app/rules/htmldrop-app-rules.yml
  title: ''
  type: Spectral
  url: rules/htmldrop-app-rules.yml
- group: design
  href: https://artifacts.apis.io/htmldrop-app/json-ld/htmldrop-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/htmldrop-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/htmldrop-app/vocabulary/htmldrop-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/htmldrop-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/htmldrop-app/data-model/htmldrop-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/htmldrop-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/htmldrop-app/cli/htmldrop-app-cli.yml
  title: ''
  type: CLI
  url: cli/htmldrop-app-cli.yml
- group: auth
  href: https://artifacts.apis.io/htmldrop-app/authentication/htmldrop-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/htmldrop-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/htmldrop-app/conformance/htmldrop-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/htmldrop-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/htmldrop-app/llms/htmldrop-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/htmldrop-app-llms.txt
- group: other
  href: https://artifacts.apis.io/htmldrop-app/a2a/htmldrop-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/htmldrop-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/htmldrop-app/well-known/htmldrop-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/htmldrop-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/htmldrop-app/hosts/htmldrop-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/htmldrop-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/htmldrop-app/vendors/htmldrop-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/htmldrop-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://htmldrop.app/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://htmldrop.app/status
- group: auth
  title: ''
  type: Security
  url: https://htmldrop.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://htmldrop.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://htmldrop.app/templates/pricing-tiers
- group: start
  title: ''
  type: Login
  url: https://htmldrop.app/dashboard/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/middleeastsoftware
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.htmldrop.app/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.htmldrop.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.htmldrop.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/htmldrop-app/security/htmldrop-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/htmldrop-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/htmldrop-app/security/htmldrop-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htmldrop-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://htmldrop.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.htmldrop.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.htmldrop.app/.well-known/skills/index.json
coverage:
  checked: '2026-11-11'
  detail: Docs site returns a redirect and no machine‑readable OpenAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 308
    url: https://docs.htmldrop.app
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: htmldrop provides a simple service to host and share HTML or Markdown files instantly via a unique URL. Users can drop a file in their browser and receive a real, shareable link without signup or build steps. The platform offers free anonymous usage with paid plans for higher bandwidth and custom domains, targeting developers and content creators needing quick, reliable file hosting.
image: https://htmldrop.app/icons/og-image.png
json_schemas:
- name: GetSitesIdResponse
  property_count: 6
  slug: htmldrop-app-get-sites-id-response
- name: PatchSitesIdRequest
  property_count: 5
  slug: htmldrop-app-patch-sites-id-request
- name: PostApiV1SitesResponse
  property_count: 6
  slug: htmldrop-app-post-api-v1-sites-response
- name: PostSitesIdUploadBundleRequest
  property_count: 3
  slug: htmldrop-app-post-sites-id-upload-bundle-request
- name: PostSitesRequest
  property_count: 2
  slug: htmldrop-app-post-sites-request
- name: PostSitesResponse
  property_count: 6
  slug: htmldrop-app-post-sites-response
jsonld:
- class_count: 15
  name: Htmldrop App Context
  property_count: 19
  slug: htmldrop-app-context
layout: provider
modified: '2026-11-11'
name: htmldrop
nav: Providers
network: true
overview: 'htmldrop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include File Hosting, HTML, Markdown, URL Shorteners, and Developer Tools.


  The htmldrop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  htmldrop''s developer surface includes CLI, authentication, pricing, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: htmldrop Plans Pricing
  plan_count: 3
  slug: htmldrop-app-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: htmldrop API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: htmldrop-app-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 43.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.1
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
screenshot: https://apis.io/screenshots/htmldrop-app/htmldrop-app-2026-12-08T215228.png
security:
- kind: authentication
  name: htmldrop Authentication
  slug: htmldrop-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: htmldrop Domain Security
  slug: htmldrop-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: htmldrop Vulnerability Disclosure
  slug: htmldrop-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: htmldrop-app
tags:
- File Hosting
- HTML
- Markdown
- URL Shorteners
- Developer Tools
website: https://htmldrop.app/
---
