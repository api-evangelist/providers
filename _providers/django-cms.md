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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Django CMS Agentic Access
  operation_count: 23
  slug: django-cms-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://example.com/api/
  baseurl_source: declared
  description: Page breadcrumb trails
  name: Django CMS Breadcrumbs API
  slug: django-cms-breadcrumbs-api
- baseURL: https://example.com/api/
  baseurl_source: declared
  description: Health check endpoint for monitoring
  name: Django CMS Health API
  slug: django-cms-health-api
- baseURL: https://example.com/api/
  baseurl_source: declared
  description: Site language configuration
  name: Django CMS Languages API
  slug: django-cms-languages-api
- baseURL: https://example.com/api/
  baseurl_source: declared
  description: Navigation menu structures
  name: Django CMS Menus API
  slug: django-cms-menus-api
- baseURL: https://example.com/api/
  baseurl_source: declared
  description: CMS page content and tree structure
  name: Django CMS Pages API
  slug: django-cms-pages-api
- baseURL: https://example.com/api/
  baseurl_source: declared
  description: Placeholder content with nested plugin data
  name: Django CMS Placeholders API
  slug: django-cms-placeholders-api
- baseURL: https://example.com/api/
  baseurl_source: declared
  description: Plugin type definitions and schema
  name: Django CMS Plugins API
  slug: django-cms-plugins-api
artifact_total: 22
collections:
- collection_type: open
  name: djangocms-rest Breadcrumbs API
  slug: open-django-cms-breadcrumbs-api
- collection_type: open
  name: djangocms-rest Breadcrumbs Health API
  slug: open-django-cms-health-api
- collection_type: open
  name: djangocms-rest Breadcrumbs Languages API
  slug: open-django-cms-languages-api
- collection_type: open
  name: djangocms-rest Breadcrumbs Menus API
  slug: open-django-cms-menus-api
- collection_type: open
  name: djangocms-rest Breadcrumbs Pages API
  slug: open-django-cms-pages-api
- collection_type: open
  name: djangocms-rest Breadcrumbs Placeholders API
  slug: open-django-cms-placeholders-api
- collection_type: open
  name: djangocms-rest Breadcrumbs Plugins API
  slug: open-django-cms-plugins-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/django-cms/djangocms-rest/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/django-cms/djangocms-rest/releases
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/django-cms/djangocms-rest/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/django-cms/agentic-access/django-cms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/django-cms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/django-cms/security/django-cms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/django-cms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.django-cms.org/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.django-cms.org/en/latest/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/django-cms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/django-cms-association
- group: company
  title: ''
  type: Blog
  url: https://www.django-cms.org/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.django-cms.org/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.django-cms.org/
- group: other
  title: ''
  type: X
  url: https://x.com/djangocms
- group: commercial
  href: https://artifacts.apis.io/django-cms/plans/django-cms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/django-cms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/django-cms/rate-limits/django-cms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/django-cms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/django-cms/finops/django-cms-finops.yml
  title: ''
  type: FinOps
  url: finops/django-cms-finops.yml
- group: commercial
  href: https://artifacts.apis.io/django-cms/terms/django-cms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/django-cms-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/django-cms/data-license/django-cms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/django-cms-data-license.yml
created: '2026-06-13'
description: Django CMS is an open-source, enterprise-grade content management system built on Django and Python. It provides a REST API via the djangocms-rest package (built on Django REST Framework and drf-spectacular) that exposes pages, plugins, placeholders, navigation menus, breadcrumbs, and content structures as a browsable, read-only JSON/OpenAPI 3 interface. The API enables headless CMS deployments, allowing decoupled frontend applications — SPAs, static site generators, and mobile apps — to consume CMS-managed content with full multi-language and multi-site support.
finops:
- has_sources: false
  method: generated
  name: Django CMS Finops
  primary_unit: ''
  service_category: ''
  slug: django-cms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/django-cms.png
json_schemas:
- name: Django CMS Page Content
  property_count: 22
  slug: djangocms-page-content
jsonld:
- class_count: 0
  name: Djangocms Context
  property_count: 47
  slug: djangocms-context
layout: provider
modified: '2026-06-13'
name: Django CMS
nav: Providers
network: true
overview: 'Django CMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Breadcrumbs API, Health API, Languages API, and 4 more. Tagged areas include CMS, Content Management, Django, Python, and Headless CMS.


  The Django CMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Django CMS''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Django CMS Plans Pricing
  plan_count: 3
  slug: django-cms-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Django CMS Rate Limits
  slug: django-cms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Django CMS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: django-cms-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: -0.88
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.53
  coverage:
    artifact_dirs: 17
    catalog_earned: 58.7
    catalog_earned_first_party: 0.0
    catalog_gap: 56.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 58.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 25.0
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/django-cms/django-cms-2026-06-20T180058.png
security:
- kind: domain-security
  name: Django CMS Domain Security
  slug: django-cms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: django-cms
tags:
- CMS
- Content Management
- Django
- Python
- Headless CMS
- REST API
- Open Source
- Pages
- Plugins
- Placeholders
website: https://www.django-cms.org/en/
---
