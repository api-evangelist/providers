---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Wagtail REST API v2 exposes site content — pages, images, documents, and redirects — as JSON. Endpoints support filtering by field value, tree relationships (child_of, ancestor_of, descendant_of),
  name: Wagtail API v2
  slug: wagtail-api-v2
- description: 'Wagtail API v3, a preview introduced in Wagtail 8.0 and built on Django Ninja, adds authenticated CMS writes to content reads: create and update pages, images, documents and snippets, save draft revis'
  name: Wagtail API v3
  slug: wagtail-api-v3
- description: Wagtail CMS API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Wagtail CMS API
  slug: wagtail-api
artifact_total: 17
common:
- group: design
  href: https://artifacts.apis.io/wagtail/rules/wagtail-rules.yml
  title: ''
  type: Spectral
  url: rules/wagtail-rules.yml
- group: design
  href: https://artifacts.apis.io/wagtail/json-ld/wagtail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wagtail-context.jsonld
- group: design
  href: https://artifacts.apis.io/wagtail/vocabulary/wagtail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wagtail-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wagtail/data-model/wagtail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wagtail-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wagtail/authentication/wagtail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wagtail-authentication.yml
- group: design
  href: https://artifacts.apis.io/wagtail/conformance/wagtail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wagtail-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wagtail/llms/wagtail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wagtail-llms.txt
- group: auth
  href: https://artifacts.apis.io/wagtail/well-known/wagtail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wagtail-security.txt
- group: agent
  href: https://artifacts.apis.io/wagtail/well-known/wagtail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wagtail-well-known.yml
- group: other
  href: https://artifacts.apis.io/wagtail/hosts/wagtail-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wagtail-hosts.yml
- group: build
  href: https://artifacts.apis.io/wagtail/integrations/wagtail-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wagtail-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wagtail/vendors/wagtail-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wagtail-vendors.yml
- group: build
  href: https://artifacts.apis.io/wagtail/packages/wagtail-packages.yml
  title: ''
  type: SDKs
  url: packages/wagtail-packages.yml
- group: build
  href: https://artifacts.apis.io/wagtail/packages/wagtail-packages.yml
  title: ''
  type: Packages
  url: packages/wagtail-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wagtail.org/wagtail-space-2026/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://wagtail.org/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://wagtail.org/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wagtail.org/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.wagtail.org/en/stable/releases/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wagtail.org/en/stable/reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wagtail.org/en/stable/getting_started/index.html
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-api
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-backend
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-content-modeling
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-frontend
- group: agent
  title: ''
  type: AgentSkill
  url: https://github.com/wagtail/agent-skills/tree/main/skills/wagtail-upgrade
- group: auth
  href: https://artifacts.apis.io/wagtail/security/wagtail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wagtail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wagtail/security/wagtail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wagtail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wagtail.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wagtail.org/en/latest/advanced_topics/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/wagtail
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wagtail-cms
- group: company
  title: ''
  type: Blog
  url: https://wagtail.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://wagtail.org/services/
- group: other
  title: ''
  type: X
  url: https://twitter.com/WagtailCMS
- group: commercial
  href: https://artifacts.apis.io/wagtail/plans/wagtail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wagtail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wagtail/rate-limits/wagtail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wagtail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wagtail/finops/wagtail-finops.yml
  title: ''
  type: FinOps
  url: finops/wagtail-finops.yml
- group: company
  href: https://artifacts.apis.io/wagtail/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/wagtail/json-ld/wagtail.json
  title: ''
  type: JSONLD
  url: json-ld/wagtail.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wagtail/wip-maintainer-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/wagtail/wip-maintainer-workflows
coverage:
  checked: '2026-12-19'
  detail: Documentation provides API usage but no OpenAPI or other machine-readable contract is publicly available.
  evidence:
  - status: 200
    url: https://docs.wagtail.org/en/stable/advanced_topics/api/v3/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Meet Wagtail, an open-source Django content management system powered by Python. It offers a flexible, headless-friendly REST API (v2 and v3) that delivers JSON-formatted pages, images, documents, snippets, and custom content types. The API supports filtering, full‑text search, field selection, and pagination, enabling developers to build fast, scalable web and mobile experiences. Wagtail is trusted by organisations such as NASA, Google, NHS, Mozilla, MIT, and many others worldwide, providing a robust platform for modern digital publishing.
finops:
- has_sources: false
  method: generated
  name: Wagtail CMS Finops
  primary_unit: ''
  service_category: ''
  slug: wagtail-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wagtail.png
json_schemas:
- name: DeleteApiV3Pages3Response
  property_count: 6
  slug: wagtail-delete-api-v3-pages3-response
- name: GetApiV2EndpointNameResponse
  property_count: 8
  slug: wagtail-get-api-v2-endpoint-name-response
- name: GetApiV2PagesResponse
  property_count: 12
  slug: wagtail-get-api-v2-pages-response
- name: PatchApiV3Pages3Response
  property_count: 6
  slug: wagtail-patch-api-v3-pages3-response
- name: PostApiV3SitesRequest2
  property_count: 5
  slug: wagtail-post-api-v3-sites-request2
- name: PostSitesRequest
  property_count: 5
  slug: wagtail-post-sites-request
jsonld:
- class_count: 22
  name: Wagtail Context
  property_count: 22
  slug: wagtail-context
layout: provider
modified: '2026-06-13'
name: Wagtail CMS
nav: Providers
network: true
overview: 'Wagtail CMS is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Content Management, Django, Python, and Headless CMS.


  The Wagtail CMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wagtail CMS''s developer surface includes authentication, changelog, API reference, getting-started guide, documentation, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Wagtail CMS Plans Pricing
  plan_count: 5
  slug: wagtail-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Wagtail CMS Rate Limits
  slug: wagtail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Wagtail CMS API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 2
  slug: wagtail-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 39.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 55.1
    discoverability: 80.4
    operational_transparency: 38.1
  previous_composite: 42.1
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wagtail/wagtail-2026-06-20T201200.png
security:
- kind: authentication
  name: Wagtail CMS Authentication
  slug: wagtail-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wagtail CMS Domain Security
  slug: wagtail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wagtail CMS Vulnerability Disclosure
  slug: wagtail-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wagtail
tags:
- CMS
- Content Management
- Django
- Python
- Headless CMS
- Open Source
- REST API
- Pages
- Image
- Documents
website: https://wagtail.org
---
