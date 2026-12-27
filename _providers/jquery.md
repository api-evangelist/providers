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
api_count: 2
apis:
- description: The core jQuery API for DOM manipulation, event handling, AJAX, effects, animation, and other JavaScript utilities. Documents selectors, methods, and events for working with the DOM in a cross-browser
  name: jQuery Core API
  slug: jquery-core-api
- description: Content Delivery Network endpoints for serving jQuery and related plugin library files (jQuery, jQuery UI, jQuery Mobile, QUnit, Color, PEP) over HTTPS for direct inclusion in web pages.
  name: jQuery CDN
  slug: jquery-cdn
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/jquery/plans/jquery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jquery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jquery/rate-limits/jquery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jquery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jquery/finops/jquery-finops.yml
  title: ''
  type: FinOps
  url: finops/jquery-finops.yml
- group: auth
  href: https://artifacts.apis.io/jquery/security/jquery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jquery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jquery.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.jquery.com
- group: company
  title: ''
  type: Blog
  url: https://blog.jquery.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jquery
- group: build
  title: ''
  type: Source Code
  url: https://github.com/jquery/jquery
- group: commercial
  title: ''
  type: License
  url: https://github.com/jquery/jquery/blob/main/LICENSE.txt
- group: operate
  title: ''
  type: Issues
  url: https://github.com/jquery/jquery/issues
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/jquery
- group: other
  title: ''
  type: Contributing
  url: https://contribute.jquery.org
- group: operate
  title: ''
  type: Community
  url: https://forum.jquery.com
created: '2024-01-01'
description: jQuery is a fast, small, and feature-rich JavaScript library that makes HTML document traversal and manipulation, event handling, animation, and Ajax much simpler with an easy-to-use API that works across a multitude of browsers. Only about 30kB minified and gzipped, available as an AMD module, and CSS3 compliant. jQuery 4.0 is the current release; jQuery 3.x receives critical updates only.
finops:
- has_sources: false
  method: generated
  name: jQuery Finops
  primary_unit: request
  service_category: API
  slug: jquery-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jquery.png
layout: provider
modified: '2026-04-28'
name: jQuery
nav: Providers
network: true
overview: 'jQuery is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AJAX, DOM Manipulation, Frontend, JavaScript, and Library.


  jQuery''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: jQuery Plans Pricing
  plan_count: 3
  slug: jquery-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: jQuery Rate Limits
  slug: jquery-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jquery/jquery-2026-06-20T183810.png
security:
- kind: domain-security
  name: jQuery Domain Security
  slug: jquery-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jquery
tags:
- AJAX
- DOM Manipulation
- Frontend
- JavaScript
- Library
website: https://jquery.com
---
