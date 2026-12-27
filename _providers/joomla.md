---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The built-in Joomla Web Services API provides RESTful JSON endpoints for managing articles, categories, contacts, banners, menus, modules, tags, custom fields, and user accounts in a Joomla installati
  name: Joomla Web Services API
  slug: joomla-web-services-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/joomla/security/joomla-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/joomla-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/joomla/security/joomla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joomla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joomla.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joomla.org/J4.x:Joomla_Core_APIs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/joomla
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joomla
- group: company
  title: ''
  type: Blog
  url: https://community.joomla.org/blogs.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joomla.org/download.html
- group: other
  title: ''
  type: X
  url: https://twitter.com/joomla
- group: commercial
  href: https://artifacts.apis.io/joomla/plans/joomla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joomla-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/joomla/rate-limits/joomla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/joomla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/joomla/finops/joomla-finops.yml
  title: ''
  type: FinOps
  url: finops/joomla-finops.yml
- group: company
  href: https://artifacts.apis.io/joomla/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/joomla/json-ld/joomla.json
  title: ''
  type: JSONLD
  url: json-ld/joomla.json
created: 2026-06-13
description: Joomla is a free and open-source content management system (CMS) built in PHP that includes a built-in REST API for managing core content types. The Web Services API provides JSON endpoints for articles, categories, contacts, banners, menus, modules, tags, fields, and user accounts. Authentication is handled via Bearer tokens with optional HMAC security, and every endpoint requires authentication unless explicitly marked public. Joomla is maintained entirely by volunteers and released under the GNU General Public License.
finops:
- has_sources: false
  method: generated
  name: Joomla Finops
  primary_unit: ''
  service_category: ''
  slug: joomla-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/joomla.png
layout: provider
modified: '2026-06-13'
name: Joomla
nav: Providers
network: true
overview: 'Joomla is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Content Management, Open Source, PHP, and REST API.


  Joomla''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Joomla Plans Pricing
  plan_count: 1
  slug: joomla-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Joomla Rate Limits
  slug: joomla-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 13.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joomla/joomla-2026-06-20T183801.png
security:
- kind: domain-security
  name: Joomla Domain Security
  slug: joomla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Joomla Vulnerability Disclosure
  slug: joomla-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: joomla
tags:
- CMS
- Content Management
- Open Source
- PHP
- REST API
- Articles
- Categories
- Contacts
- Menus
- Modules
- User
website: https://www.joomla.org
---
