---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 102
  human_in_the_loop: 0
  name: Weblate Agentic Access
  operation_count: 177
  slug: weblate-agentic-access
  summary_line: 177 operations · 102 acting
api_count: 1
apis:
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The categories API from Weblate — 5 operation(s) for categories.
  name: Weblate Categories API
  slug: weblate-categories-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The changes API from Weblate — 2 operation(s) for changes.
  name: Weblate Changes API
  slug: weblate-changes-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Added in version 4.0.
  name: Weblate Component Lists API
  slug: weblate-component-lists-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The components API from Weblate — 17 operation(s) for components.
  name: Weblate Components API
  slug: weblate-components-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The contributions API from Weblate — 1 operation(s) for contributions.
  name: Weblate Contributions API
  slug: weblate-contributions-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Added in version 4.0.
  name: Weblate Groups API
  slug: weblate-groups-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Notification hooks allow external applications to notify Weblate that the VCS repository has been updated. You can use repository endpoints for projects, components and translations to update individu
  name: Weblate Hooks API
  slug: weblate-hooks-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The languages API from Weblate — 3 operation(s) for languages.
  name: Weblate Languages API
  slug: weblate-languages-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Added in version 4.14.
  name: Weblate Memory API
  slug: weblate-memory-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The metrics API from Weblate — 1 operation(s) for metrics.
  name: Weblate Metrics API
  slug: weblate-metrics-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The projects API from Weblate — 20 operation(s) for projects.
  name: Weblate Projects API
  slug: weblate-projects-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The roles API from Weblate — 2 operation(s) for roles.
  name: Weblate Roles API
  slug: weblate-roles-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The schema API from Weblate — 1 operation(s) for schema.
  name: Weblate Schema API
  slug: weblate-schema-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The screenshots API from Weblate — 5 operation(s) for screenshots.
  name: Weblate Screenshots API
  slug: weblate-screenshots-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Added in version 4.18.
  name: Weblate Search API
  slug: weblate-search-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Many endpoints support displaying statistics for their objects.
  name: Weblate Statistics API
  slug: weblate-statistics-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Added in version 4.4. Listing of the tasks is currently not available.
  name: Weblate Tasks API
  slug: weblate-tasks-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: The translations API from Weblate — 10 operation(s) for translations.
  name: Weblate Translations API
  slug: weblate-translations-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: A unit is a single piece of a translation which pairs a source string with a corresponding translated string and also contains some related metadata. The term is derived from the Translate Toolkit and
  name: Weblate Units API
  slug: weblate-units-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Added in version 4.0.
  name: Weblate Users API
  slug: weblate-users-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Notifications sent by Weblate.
  name: Weblate Webhooks API
  slug: weblate-webhooks-api
- baseURL: https://hosted.weblate.org/api/
  baseurl_source: declared
  description: Added in version 4.4.1.
  name: Weblate Add Ons API
  slug: weblate-add-ons-api
artifact_total: 62
collections:
- collection_type: open
  name: Weblate's REST addons API
  slug: open-weblate-addons-api
- collection_type: open
  name: Weblate's REST addons categories API
  slug: open-weblate-categories-api
- collection_type: open
  name: Weblate's REST addons changes API
  slug: open-weblate-changes-api
- collection_type: open
  name: Weblate's REST addons component-lists API
  slug: open-weblate-component-lists-api
- collection_type: open
  name: Weblate's REST addons components API
  slug: open-weblate-components-api
- collection_type: open
  name: Weblate's REST addons contributions API
  slug: open-weblate-contributions-api
- collection_type: open
  name: Weblate's REST addons groups API
  slug: open-weblate-groups-api
- collection_type: open
  name: Weblate's REST addons hooks API
  slug: open-weblate-hooks-api
- collection_type: open
  name: Weblate's REST addons languages API
  slug: open-weblate-languages-api
- collection_type: open
  name: Weblate's REST addons memory API
  slug: open-weblate-memory-api
- collection_type: open
  name: Weblate's REST addons metrics API
  slug: open-weblate-metrics-api
- collection_type: open
  name: Weblate's REST addons projects API
  slug: open-weblate-projects-api
- collection_type: open
  name: Weblate's REST addons roles API
  slug: open-weblate-roles-api
- collection_type: open
  name: Weblate's REST addons schema API
  slug: open-weblate-schema-api
- collection_type: open
  name: Weblate's REST addons screenshots API
  slug: open-weblate-screenshots-api
- collection_type: open
  name: Weblate's REST addons search API
  slug: open-weblate-search-api
- collection_type: open
  name: Weblate's REST addons statistics API
  slug: open-weblate-statistics-api
- collection_type: open
  name: Weblate's REST addons tasks API
  slug: open-weblate-tasks-api
- collection_type: open
  name: Weblate's REST addons translations API
  slug: open-weblate-translations-api
- collection_type: open
  name: Weblate's REST addons units API
  slug: open-weblate-units-api
- collection_type: open
  name: Weblate's REST addons users API
  slug: open-weblate-users-api
common:
- group: other
  href: https://artifacts.apis.io/weblate/capabilities/weblate-capability-edges.yml
  title: Weblate Business Capability Map
  type: CapabilityMap
  url: capabilities/weblate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weblate/agentic-access/weblate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weblate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weblate/security/weblate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weblate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weblate/security/weblate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weblate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weblate/authentication/weblate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weblate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://weblate.org/en/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.weblate.org/en/latest/api.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/WeblateOrg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weblate/
- group: company
  title: ''
  type: Blog
  url: https://weblate.org/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://weblate.org/en/hosting/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.weblate.org/
- group: other
  title: ''
  type: X
  url: https://x.com/WeblateOrg
- group: commercial
  href: https://artifacts.apis.io/weblate/plans/weblate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weblate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weblate/rate-limits/weblate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weblate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weblate/finops/weblate-finops.yml
  title: ''
  type: FinOps
  url: finops/weblate-finops.yml
created: '2026-06-13'
description: Weblate is an open-source web-based localization platform that provides a comprehensive REST API for managing translation projects, components, strings, and contributors. The platform enables continuous localization workflows with tight version control integration, supporting Git, GitHub, GitLab, and other VCS systems. Developers can use the API to automate translation management, trigger repository synchronization, retrieve translation statistics, and orchestrate automated translation workflows. Weblate is available as a hosted SaaS service or as a self-hosted open-source deployment.
examples:
- key_count: 2
  name: Weblate Create Unit Example
  slug: weblate-create-unit-example
- key_count: 4
  name: Weblate List Projects Example
  slug: weblate-list-projects-example
- key_count: 2
  name: Weblate Memory Lookup Example
  slug: weblate-memory-lookup-example
- key_count: 2
  name: Weblate Repository Push Example
  slug: weblate-repository-push-example
- key_count: 24
  name: Weblate Translation Statistics Example
  slug: weblate-translation-statistics-example
finops:
- has_sources: false
  method: generated
  name: Weblate Finops
  primary_unit: ''
  service_category: ''
  slug: weblate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weblate.png
json_schemas:
- name: Weblate backup
  property_count: 5
  slug: weblate-backup.schema
- name: Weblate component backup
  property_count: 5
  slug: weblate-component.schema
- name: Weblate Translation Memory Schema
  property_count: 0
  slug: weblate-memory.schema
- name: Weblate Messaging
  property_count: 14
  slug: weblate-messaging.schema
- name: Weblate user data export
  property_count: 3
  slug: weblate-userdata.schema
jsonld:
- class_count: 2
  name: Weblate Context
  property_count: 69
  slug: weblate-context
layout: provider
modified: '2026-06-13'
name: Weblate
nav: Providers
network: true
overview: 'Weblate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Categories API, Changes API, Component Lists API, and 19 more. Tagged areas include Localization, Translation, Internationalization, Open Source, and Continuous Localization.


  The Weblate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weblate''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Weblate Plans Pricing
  plan_count: 10
  slug: weblate-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Weblate Rate Limits
  slug: weblate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Weblate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: weblate-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.43
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 61.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 22
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weblate/weblate-2026-06-20T201333.png
security:
- kind: authentication
  name: Weblate Authentication
  slug: weblate-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Weblate Domain Security
  slug: weblate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Weblate Vulnerability Disclosure
  slug: weblate-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: weblate
tags:
- Localization
- Translation
- Internationalization
- Open Source
- Continuous Localization
- Version Control
website: https://weblate.org/en/
---
