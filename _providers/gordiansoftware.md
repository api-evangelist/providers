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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Gordiansoftware Agentic Access
  operation_count: 16
  slug: gordiansoftware-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.gordiansoftware.com
  baseurl_source: declared
  description: Our API is designed for both server and client calls. Use the API key for server-to-server calls and the JWT trip tokens for client-to-server calls.
  name: Gordiansoftware Authorization API
  slug: gordiansoftware-authorization-api
- baseURL: https://api.gordiansoftware.com
  baseurl_source: declared
  description: Manage the basket items of a trip.
  name: Gordiansoftware Basket API
  slug: gordiansoftware-basket-api
- baseURL: https://api.gordiansoftware.com
  baseurl_source: declared
  description: Receive notifications for trip events.
  name: Gordiansoftware Callbacks API
  slug: gordiansoftware-callbacks-api
- baseURL: https://api.gordiansoftware.com
  baseurl_source: declared
  description: Cancel flights and some ancillaries.
  name: Gordiansoftware Cancel API
  slug: gordiansoftware-cancel-api
- baseURL: https://api.gordiansoftware.com
  baseurl_source: declared
  description: Endpoints related to refunds.
  name: Gordiansoftware Refunds API
  slug: gordiansoftware-refunds-api
- baseURL: https://api.gordiansoftware.com
  baseurl_source: declared
  description: Search for tickets and ancillaries. You can start a search for one or multiple kinds of product at once.
  name: Gordiansoftware Search API
  slug: gordiansoftware-search-api
- baseURL: https://api.gordiansoftware.com
  baseurl_source: declared
  description: 'Trips are the start of all the interactions with the Gordian API. For each user of your site planning or managing a trip, create a `trip` in the Gordian API. You get a `trip_id` to access content for '
  name: Gordiansoftware Trip API
  slug: gordiansoftware-trip-api
artifact_total: 16
asyncapis:
- description: ''
  name: Gordiansoftware Webhooks
  slug: gordiansoftware-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gordiansoftware/capabilities/gordiansoftware-capability-edges.yml
  title: Gordiansoftware Business Capability Map
  type: CapabilityMap
  url: capabilities/gordiansoftware-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gordiansoftware/agentic-access/gordiansoftware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gordiansoftware-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gordiansoftware/rules/gordiansoftware-rules.yml
  title: ''
  type: Spectral
  url: rules/gordiansoftware-rules.yml
- group: design
  href: https://artifacts.apis.io/gordiansoftware/vocabulary/gordiansoftware-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gordiansoftware-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gordiansoftware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gordiansoftware/asyncapi/gordiansoftware-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gordiansoftware-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/gordiansoftware/changelog/gordiansoftware-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gordiansoftware-changelog.yml
- group: start
  href: https://artifacts.apis.io/gordiansoftware/sandbox/gordiansoftware-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gordiansoftware-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gordiansoftware/authentication/gordiansoftware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gordiansoftware-authentication.yml
- group: design
  href: https://artifacts.apis.io/gordiansoftware/errors/gordiansoftware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gordiansoftware-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gordiansoftware/conformance/gordiansoftware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gordiansoftware-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gordiansoftware/llms/gordiansoftware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gordiansoftware-llms.txt
- group: other
  href: https://artifacts.apis.io/gordiansoftware/hosts/gordiansoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gordiansoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/gordiansoftware/vendors/gordiansoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gordiansoftware-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gordiansoftware.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.gordiansoftware.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gordiansoftware.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gordiansoftware
- group: auth
  href: https://artifacts.apis.io/gordiansoftware/security/gordiansoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gordiansoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gordiansoftware.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gordiansoftware.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gordiansoftware.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gordiansoftware.com/#get-started-with-gordian-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gordiansoftware.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gordiansoftware.com/privacy-policy
created: '2026-12-02'
description: Gordian Software provides a unified API platform for airline ancillary services, enabling travel platforms and airlines to integrate and sell ancillary products such as baggage, seat selection, and lounge access. The company aims to simplify complex airline data and streamline revenue generation through a single, customizable API and widget solutions. Founded in 2017, Gordian serves global travel platforms, offering extensive documentation, SDKs, and support to accelerate integration and improve traveler experiences.
image: https://cdn.prod.website-files.com/6541f811c268b170154c1d54/658246b16eba88afe762be1b_Gordian_Homepage_OGI.webp
layout: provider
modified: '2026-12-02'
name: Gordiansoftware
nav: Providers
network: true
overview: 'Gordiansoftware publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authorization API, Basket API, Callbacks API, and 4 more. Tagged areas include Company, Travel Tech, Airline Ancillaries, API Platform, and Software-as-a-Service.


  The Gordiansoftware catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gordiansoftware''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 19 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Gordiansoftware API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: gordiansoftware-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.5
    developer_ergonomics: 37.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gordiansoftware/gordiansoftware-2026-12-08T212941.png
security:
- kind: authentication
  name: Gordiansoftware Authentication
  slug: gordiansoftware-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gordiansoftware Domain Security
  slug: gordiansoftware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: gordiansoftware-authorize-and-refresh
  slug: gordiansoftware-authorize-and-refresh
  url: https://artifacts.apis.io/gordiansoftware/skills/gordiansoftware-authorize-and-refresh.md
- name: gordiansoftware-basket-update-and-check
  slug: gordiansoftware-basket-update-and-check
  url: https://artifacts.apis.io/gordiansoftware/skills/gordiansoftware-basket-update-and-check.md
- name: gordiansoftware-cancel-trip
  slug: gordiansoftware-cancel-trip
  url: https://artifacts.apis.io/gordiansoftware/skills/gordiansoftware-cancel-trip.md
- name: gordiansoftware-manage-callback-subscription
  slug: gordiansoftware-manage-callback-subscription
  url: https://artifacts.apis.io/gordiansoftware/skills/gordiansoftware-manage-callback-subscription.md
slug: gordiansoftware
tags:
- Company
- Travel Tech
- Airline Ancillaries
- API Platform
- Software-as-a-Service
website: https://www.gordiansoftware.com
---
