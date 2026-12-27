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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 0
  name: Lokalise Agentic Access
  operation_count: 196
  slug: lokaliseinc-agentic-access
  summary_line: 196 operations · 101 acting
api_count: 5
apis:
- baseURL: https://api.lokalise.com
  baseurl_source: declared
  description: The Audit Logs API from Lokalise, for audit logs.
  name: Lokalise Audit Logs API
  slug: lokaliseinc-audit-logs-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Branches API from Lokalise, for branches.
  name: Lokalise Branches API
  slug: lokaliseinc-branches-api
- baseURL: https://ota.lokalise.com
  baseurl_source: declared
  description: The Bundle freezes API from Lokalise, for bundle freezes.
  name: Lokalise Bundle freezes API
  slug: lokaliseinc-bundle-freezes-api
- baseURL: https://ota.lokalise.com
  baseurl_source: declared
  description: The Bundle management API from Lokalise, for bundle management.
  name: Lokalise Bundle management API
  slug: lokaliseinc-bundle-management-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Comments API from Lokalise, for comments.
  name: Lokalise Comments API
  slug: lokaliseinc-comments-api
- baseURL: https://api.lokalise.com/vantage
  baseurl_source: declared
  description: 'The content itself: the smallest logical part of an item to be translated, such as a product title, a product description, or a key in a JSON file.'
  name: Lokalise Content units API
  slug: lokaliseinc-content-units-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Contributors API from Lokalise, for contributors.
  name: Lokalise Contributors API
  slug: lokaliseinc-contributors-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Custom Translation Statuses API from Lokalise, for custom translation statuses.
  name: Lokalise Custom Translation Statuses API
  slug: lokaliseinc-custom-translation-statuses-api
- baseURL: https://api.lokalise.com/vantage
  baseurl_source: declared
  description: Download a project's translated content as files. Start an export with `POST /exports`, poll `GET /exports/{exportId}` until it completes, then get a download link from `GET /exports/{exportId}/downlo
  name: Lokalise Export API
  slug: lokaliseinc-export-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Files API from Lokalise, for files.
  name: Lokalise Files API
  slug: lokaliseinc-files-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Glossary API from Lokalise, for glossary.
  name: Lokalise Glossary API
  slug: lokaliseinc-glossary-api
- baseURL: https://api.lokalise.com/vantage
  baseurl_source: declared
  description: Upload files and import them into a project as source content. Stage the files with `POST /uploads`, upload each file to the URL in the response, then confirm the uploads with `POST /uploads/actions/c
  name: Lokalise Import API
  slug: lokaliseinc-import-api
- baseURL: https://api.lokalise.com/vantage
  baseurl_source: declared
  description: Logical pieces of content to translate, such as a shop product, a blog post, or a file. An item groups multiple content units together.
  name: Lokalise Items API
  slug: lokaliseinc-items-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The JWT tokens API from Lokalise, for jwt tokens.
  name: Lokalise JWT tokens API
  slug: lokaliseinc-jwt-tokens-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Keys API from Lokalise, for keys.
  name: Lokalise Keys API
  slug: lokaliseinc-keys-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Languages API from Lokalise, for languages.
  name: Lokalise Languages API
  slug: lokaliseinc-languages-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Orders API from Lokalise, for orders.
  name: Lokalise Orders API
  slug: lokaliseinc-orders-api
- baseURL: https://ota.lokalise.com
  baseurl_source: declared
  description: The OTA bundles API from Lokalise, for ota bundles.
  name: Lokalise OTA bundles API
  slug: lokaliseinc-ota-bundles-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Payment Cards API from Lokalise, for payment cards.
  name: Lokalise Payment Cards API
  slug: lokaliseinc-payment-cards-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Permission Templates API from Lokalise, for permission templates.
  name: Lokalise Permission Templates API
  slug: lokaliseinc-permission-templates-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Projects API from Lokalise, for projects.
  name: Lokalise Projects API
  slug: lokaliseinc-projects-api
- baseURL: https://ota.lokalise.com
  baseurl_source: declared
  description: The Publishing API from Lokalise, for publishing.
  name: Lokalise Publishing API
  slug: lokaliseinc-publishing-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Queued Processes API from Lokalise, for queued processes.
  name: Lokalise Queued Processes API
  slug: lokaliseinc-queued-processes-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Screenshots API from Lokalise, for screenshots.
  name: Lokalise Screenshots API
  slug: lokaliseinc-screenshots-api
- baseURL: https://ota.lokalise.com
  baseurl_source: declared
  description: The SDK tokens API from Lokalise, for sdk tokens.
  name: Lokalise SDK tokens API
  slug: lokaliseinc-sdk-tokens-api
- baseURL: https://api.lokalise.com/vantage
  baseurl_source: declared
  description: The Segments API from Lokalise, for segments.
  name: Lokalise Segments API
  slug: lokaliseinc-segments-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Snapshots API from Lokalise, for snapshots.
  name: Lokalise Snapshots API
  slug: lokaliseinc-snapshots-api
- baseURL: https://ota.lokalise.com
  baseurl_source: declared
  description: The Statistics API from Lokalise, for statistics.
  name: Lokalise Statistics API
  slug: lokaliseinc-statistics-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Tasks API from Lokalise, for tasks.
  name: Lokalise Tasks API
  slug: lokaliseinc-tasks-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Team Groups API from Lokalise, for team groups.
  name: Lokalise Team Groups API
  slug: lokaliseinc-team-groups-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Team User Billing Details API from Lokalise, for team user billing details.
  name: Lokalise Team User Billing Details API
  slug: lokaliseinc-team-user-billing-details-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Team Users API from Lokalise, for team users.
  name: Lokalise Team Users API
  slug: lokaliseinc-team-users-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Teams API from Lokalise, for teams.
  name: Lokalise Teams API
  slug: lokaliseinc-teams-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Translation Providers API from Lokalise, for translation providers.
  name: Lokalise Translation Providers API
  slug: lokaliseinc-translation-providers-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Translations API from Lokalise, for translations.
  name: Lokalise Translations API
  slug: lokaliseinc-translations-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Users API from Lokalise, for users.
  name: Lokalise Users API
  slug: lokaliseinc-users-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: The Webhooks API from Lokalise, for webhooks.
  name: Lokalise Webhooks API
  slug: lokaliseinc-webhooks-api
- baseURL: https://api.lokalise.com/api2
  baseurl_source: declared
  description: 'Workflows in a project: multi-step automations, configured in the Lokalise UI, that translate and review the keys changed since their last run.'
  name: Lokalise Workflows API
  slug: lokaliseinc-workflows-api
artifact_total: 50
common:
- group: other
  href: https://artifacts.apis.io/lokaliseinc/capabilities/lokaliseinc-capability-edges.yml
  title: Lokalise Business Capability Map
  type: CapabilityMap
  url: capabilities/lokaliseinc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lokaliseinc/agentic-access/lokaliseinc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lokaliseinc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lokaliseinc/rules/lokaliseinc-rules.yml
  title: ''
  type: Spectral
  url: rules/lokaliseinc-rules.yml
- group: design
  href: https://artifacts.apis.io/lokaliseinc/json-ld/lokaliseinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lokaliseinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/lokaliseinc/vocabulary/lokaliseinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lokaliseinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lokaliseinc/data-model/lokaliseinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lokaliseinc-data-model.yml
- group: design
  href: https://artifacts.apis.io/lokaliseinc/errors/lokaliseinc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lokaliseinc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lokaliseinc/conformance/lokaliseinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lokaliseinc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lokaliseinc/llms/lokaliseinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lokaliseinc-llms.txt
- group: auth
  href: https://artifacts.apis.io/lokaliseinc/well-known/lokaliseinc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lokaliseinc-security.txt
- group: auth
  href: https://artifacts.apis.io/lokaliseinc/well-known/lokaliseinc-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lokaliseinc-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/lokaliseinc/well-known/lokaliseinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lokaliseinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/lokaliseinc/hosts/lokaliseinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lokaliseinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/lokaliseinc/vendors/lokaliseinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lokaliseinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lokalise.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lokalise.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.lokalise.com/signup
- group: auth
  title: ''
  type: Security
  url: https://lokalise.com/product/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lokalise.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://lokalise.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lokalise
- group: operate
  title: ''
  type: ChangeLog
  url: https://lokalise.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://lokalise.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lokalise.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lokalise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.lokalise.com/reference/lokalise-rest-api
- group: auth
  href: https://artifacts.apis.io/lokaliseinc/authentication/lokaliseinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lokaliseinc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lokaliseinc/security/lokaliseinc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lokaliseinc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lokaliseinc/security/lokaliseinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lokaliseinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lokalise.com
created: '2026-12-06'
description: Lokalise provides a world‑class AI‑powered localization platform that helps product, engineering, and marketing teams translate and manage content across apps, websites, and games. The service offers in‑context editing, automated translation, custom AI models, and integrations with popular development tools, enabling rapid global releases while maintaining brand consistency. Lokalise serves enterprises and startups worldwide, emphasizing scalability, security, and collaborative workflows.
image: https://lokalise.com/uploads/Lokalise_homepage_OG_6360f6f699.webp
json_schemas:
- name: DetailedTasks
  property_count: 30
  slug: lokaliseinc-detailed-tasks
- name: Keys
  property_count: 23
  slug: lokaliseinc-keys
- name: Projects
  property_count: 13
  slug: lokaliseinc-projects
- name: Tasks
  property_count: 28
  slug: lokaliseinc-tasks
- name: WorkflowRunListItem
  property_count: 12
  slug: lokaliseinc-workflow-run-list-item
- name: WorkflowRun
  property_count: 13
  slug: lokaliseinc-workflow-run
jsonld:
- class_count: 43
  name: Lokaliseinc Context
  property_count: 210
  slug: lokaliseinc-context
layout: provider
modified: '2026-12-06'
name: Lokalise
nav: Providers
network: true
overview: 'Lokalise publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Audit Logs API, Branches API, Bundle freezes API, and 35 more. Tagged areas include Company, Localization, Artificial Intelligence, Translation, and Software-as-a-Service.


  The Lokalise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lokalise''s developer surface includes signup flow, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 23 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Lokalise API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 7
    warn: 12
  slug: lokaliseinc-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.64
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 41.9
    discoverability: 89.3
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 59.5
      derived: 0
      marker_coverage: 100.0
      total: 38
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lokaliseinc/lokaliseinc-2026-12-08T225226.png
security:
- kind: authentication
  name: Lokalise Authentication
  slug: lokaliseinc-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Lokalise Domain Security
  slug: lokaliseinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lokalise Vulnerability Disclosure
  slug: lokaliseinc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lokaliseinc
tags:
- Company
- Localization
- Artificial Intelligence
- Translation
- Software-as-a-Service
website: https://lokalise.com
---
