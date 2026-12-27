---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Salsa Engage Agentic Access
  operation_count: 80
  slug: salsa-labs-agentic-access
  summary_line: 80 operations · 36 acting
api_count: 2
apis:
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: 'REST API for integrating Salsa Engage data with other CRM systems: search, create, update and delete supporters and segments, merge supporter records, search transactions and activities, add offline d'
  name: Salsa Engage Integration API
  slug: salsa-engage-integration-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: 'Activities represent the interaction of supporters with published forms. At this time, supporters can interact with the following types of forms: * *SUBSCRIPTION_MANAGEMENT* -- Make changes to email i'
  name: Salsa Engage Activity Data API
  slug: salsa-labs-activity-data-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API calls provide general information about the activity forms.
  name: Salsa Engage Activity Form General API
  slug: salsa-labs-activity-form-general-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API calls provided summary information about submissions on activity forms.
  name: Salsa Engage Activity Form Summary API
  slug: salsa-labs-activity-form-summary-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: 'These API endpoints enable the creation, update and publication control of forms. Note, for form field attributes, leaving out a value indicates that either the default value applies, or no change to '
  name: Salsa Engage Activity Forms API
  slug: salsa-labs-activity-forms-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API endpoints allow you to manage the autoresponders for specific forms.
  name: Salsa Engage Auto Responder API
  slug: salsa-labs-autoresponder-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: The Broadcast Text API from Salsa Engage, for broadcast text.
  name: Salsa Engage Broadcast Text API
  slug: salsa-labs-broadcast-text-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API endpoints allow you to retrieve, create, and update both supporter and activity custom fields
  name: Salsa Engage Custom Fields API
  slug: salsa-labs-custom-fields-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: The Custom Targets API from Salsa Engage, for custom targets.
  name: Salsa Engage Custom Targets API
  slug: salsa-labs-custom-targets-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API endpoints allow you to create an email blast, assign targets and schedule or send the blast.
  name: Salsa Engage Email Blast API
  slug: salsa-labs-email-blast-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API endpoints provide the ability to retrieve email activity data so that integrations or third-parties can use that data for segmentation/scoring externally. For instance, when invoked, Salesfo
  name: Salsa Engage Email Results API
  slug: salsa-labs-email-results-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: The Email Series API from Salsa Engage, for email series.
  name: Salsa Engage Email Series API
  slug: salsa-labs-email-series-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: This allows you to retrieve more information about Email Blasts.
  name: Salsa Engage Emails API
  slug: salsa-labs-emails-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: This API endpoint provides the ability to fully merge all activity data for two supporter records. When invoked, all activities performed by one supporter will be merged into another supporter and the
  name: Salsa Engage Merge Supporter Records API
  slug: salsa-labs-merge-supporter-records-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API endpoints enable add and update functionality for offline donations. Offline donations can be classified as those donations that were captured/processed by a system other than the Salsa Onli
  name: Salsa Engage Offline Donations API
  slug: salsa-labs-offline-donations-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API calls provide more details about P2P Fundraisers and Teams.
  name: Salsa Engage P2P Information API
  slug: salsa-labs-p2p-information-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: The Query Rule Definitions API from Salsa Engage, for query rule definitions.
  name: Salsa Engage Query Rule Definitions API
  slug: salsa-labs-query-rule-definitions-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: This API endpoint allows you to retrieve information about segments. Segments provide the ability for you to logically group supporters and then use the grouping to target supporters in an email blast
  name: Salsa Engage Segment Data API
  slug: salsa-labs-segment-data-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API endpoints allow you to fully manage the census information about a supporter.
  name: Salsa Engage Supporter Data API
  slug: salsa-labs-supporter-data-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: These API endpoints allow you to search the information about donation intent and donation transaction data.
  name: Salsa Engage Transaction API
  slug: salsa-labs-transaction-api
- baseURL: https://api.salsalabs.org/api
  baseurl_source: declared
  description: 'This API endpoint enables you to programmatically understand how many calls are available before making a request. The returned payload will include the count of available calls as well as operations '
  name: Salsa Engage General Calls API
  slug: salsa-labs-general-calls-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/salsa-labs/agentic-access/salsa-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salsa-labs-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/salsa-labs/rate-limits/salsa-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salsa-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/salsa-labs/rules/salsa-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/salsa-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/salsa-labs/json-ld/salsa-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salsa-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/salsa-labs/vocabulary/salsa-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salsa-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/salsa-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salsa-labs/data-model/salsa-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salsa-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/salsa-labs/conventions/salsa-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salsa-labs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/salsa-labs/lifecycle/salsa-labs-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/salsa-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salsa-labs/lifecycle/salsa-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salsa-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salsa-labs/errors/salsa-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salsa-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salsa-labs/conformance/salsa-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salsa-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/salsa-labs/llms/salsa-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salsa-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/salsa-labs/hosts/salsa-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salsa-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/salsa-labs/vendors/salsa-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salsa-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/salsa-labs/packages/salsa-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/salsa-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/salsa-labs/packages/salsa-labs-packages.yml
  title: ''
  type: Packages
  url: packages/salsa-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/salsa-labs/security/salsa-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salsa-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salsa-labs/authentication/salsa-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salsa-labs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bonterratech.com/blog/salsa-labs
- group: docs
  title: ''
  type: Documentation
  url: https://bonterra.zendesk.com/hc/en-us/articles/42702542629527-Salsa-Engage-Integration-API-Overview
- group: docs
  title: ''
  type: APIReference
  url: https://api.salsalabs.org/help/integration
- group: start
  title: ''
  type: GettingStarted
  url: https://bonterra.zendesk.com/hc/en-us/articles/42702542629527-Salsa-Engage-Integration-API-Overview
- group: operate
  title: ''
  type: Support
  url: https://bonterra.zendesk.com/hc/en-us/categories/41859836575767-Salsa
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salsalabs
- group: start
  title: ''
  type: Login
  url: https://hq.salsalabs.org/#/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bonterratech.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bonterratech.com/legal/bonterra-website-terms-and-conditions
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.bonterratech.com/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.bonterratech.com/legal/privacy-policy
created: '2026-12-21'
description: 'Salsa Engage is a nonprofit fundraising, advocacy and digital engagement platform originally built by Salsa Labs (founded 2003), which EveryAction acquired in June 2021 and which is now part of Bonterra. Engage exposes two token-authenticated REST APIs on api.salsalabs.org: the Integration API for pushing and pulling supporters, segments, transactions, activities, offline donations, email blasts, email series, forms and broadcast text to and from other CRM systems, and the Web Developer API for presenting activity form, event and peer-to-peer fundraising data on a website or app.'
json_schemas:
- name: APIEmailActivitiesRequest
  property_count: 4
  slug: salsa-labs-apiemail-activities-request
- name: APIRequestDevApiActivities
  property_count: 4
  slug: salsa-labs-apirequest-dev-api-activities
- name: DonationIntentSearchRequest
  property_count: 4
  slug: salsa-labs-donation-intent-search-request
- name: DonationTransactionSearchRequest
  property_count: 4
  slug: salsa-labs-donation-transaction-search-request
- name: OfflineDonationRequest
  property_count: 4
  slug: salsa-labs-offline-donation-request
- name: SupporterSearchRequest
  property_count: 4
  slug: salsa-labs-supporter-search-request
- name: SupportersRequest
  property_count: 4
  slug: salsa-labs-supporters-request
jsonld:
- class_count: 120
  name: Salsa Labs Context
  property_count: 330
  slug: salsa-labs-context
layout: provider
modified: '2026-12-24'
name: Salsa Engage
nav: Providers
network: true
overview: 'Salsa Engage publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Integration API, Activity Data API, Activity Form General API, and 18 more. Tagged areas include Company, Non-Profit, Fundraising, Advocacy, and CRM.


  The Salsa Engage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Salsa Engage''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 25 more developer resources.'
plans:
- name: Salsa Engage Plans Pricing
  plan_count: 0
  slug: salsa-labs-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Salsa Engage Rate Limits
  slug: salsa-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Salsa Engage API Rules
  rule_count: 58
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 13
  slug: salsa-labs-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 52.9
    discoverability: 69.6
    operational_transparency: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Salsa Engage Authentication
  slug: salsa-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Salsa Engage Domain Security
  slug: salsa-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: salsa-labs-display-p2p-fundraising
  slug: salsa-labs-display-p2p-fundraising
  url: https://artifacts.apis.io/salsa-labs/skills/salsa-labs-display-p2p-fundraising.md
- name: salsa-labs-manage-segment-members
  slug: salsa-labs-manage-segment-members
  url: https://artifacts.apis.io/salsa-labs/skills/salsa-labs-manage-segment-members.md
- name: salsa-labs-send-email-blast
  slug: salsa-labs-send-email-blast
  url: https://artifacts.apis.io/salsa-labs/skills/salsa-labs-send-email-blast.md
- name: salsa-labs-sync-supporters-to-crm
  slug: salsa-labs-sync-supporters-to-crm
  url: https://artifacts.apis.io/salsa-labs/skills/salsa-labs-sync-supporters-to-crm.md
slug: salsa-labs
tags:
- Company
- Non-Profit
- Fundraising
- Advocacy
- CRM
- Email Marketing
- Donor Management
- Peer-to-Peer Fundraising
website: https://www.bonterratech.com/blog/salsa-labs
---
