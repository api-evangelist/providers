---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Userlist provides a developer‑friendly HTTP API for managing users, sending emails, handling webhooks, and building workflows. Documentation is available at the Userlist Docs site.
  name: Userlist API
  slug: userlist-api-2
- baseURL: https://push.userlist.com
  baseurl_source: declared
  description: 'Userlist API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Userlist API
  slug: userlist-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/userlist/rules/userlist-rules.yml
  title: ''
  type: Spectral
  url: rules/userlist-rules.yml
- group: design
  href: https://artifacts.apis.io/userlist/json-ld/userlist-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/userlist-context.jsonld
- group: design
  href: https://artifacts.apis.io/userlist/vocabulary/userlist-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/userlist-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/userlist/data-model/userlist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/userlist-data-model.yml
- group: design
  href: https://artifacts.apis.io/userlist/conformance/userlist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/userlist-conformance.yml
- group: agent
  href: https://artifacts.apis.io/userlist/llms/userlist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/userlist-llms.txt
- group: agent
  href: https://artifacts.apis.io/userlist/well-known/userlist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/userlist-well-known.yml
- group: other
  href: https://artifacts.apis.io/userlist/hosts/userlist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/userlist-hosts.yml
- group: other
  href: https://artifacts.apis.io/userlist/vendors/userlist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/userlist-vendors.yml
- group: build
  href: https://artifacts.apis.io/userlist/packages/userlist-packages.yml
  title: ''
  type: SDKs
  url: packages/userlist-packages.yml
- group: build
  href: https://artifacts.apis.io/userlist/packages/userlist-packages.yml
  title: ''
  type: Packages
  url: packages/userlist-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://userlist.com/docs/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://userlist.com/integrations/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://userlist.com/docs/legal/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/userlist/
- group: start
  title: ''
  type: GettingStarted
  url: https://userlist.com/solutions/user-onboarding/
- group: auth
  href: https://artifacts.apis.io/userlist/security/userlist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/userlist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://userlist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://userlist.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://userlist.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://userlist.com/blog/
coverage:
  checked: '2026-11-15'
  detail: Documentation is provided as HTML pages without a downloadable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specification.
  evidence:
  - status: 200
    url: https://userlist.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Userlist is an all‑in‑one email marketing platform designed for SaaS product marketers. It offers advanced automation, dynamic segmentation, transactional email, in‑app messaging, and workflow‑based campaigns. Users can build visual workflows, track conversion goals, and integrate with tools like Google Sheets, Make, and Chargebee. The service provides a developer‑friendly HTTP API, extensive documentation, and webhooks for real‑time event handling, helping companies nurture leads, retain customers, and scale their email communications.
image: https://userlist.com/images/social/index-eacf331f0.png
json_schemas:
- name: PostCompaniesRequest
  property_count: 4
  slug: userlist-post-companies-request
- name: PostEventsRequest
  property_count: 4
  slug: userlist-post-events-request
- name: PostMessagesRequest
  property_count: 3
  slug: userlist-post-messages-request
- name: PostRelationshipsRequest
  property_count: 3
  slug: userlist-post-relationships-request
- name: PostUsersRequest
  property_count: 5
  slug: userlist-post-users-request
- name: PostYourWebhookEndpointRequest
  property_count: 7
  slug: userlist-post-your-webhook-endpoint-request
jsonld:
- class_count: 10
  name: Userlist Context
  property_count: 14
  slug: userlist-context
layout: provider
modified: '2026-11-15'
name: Userlist
nav: Providers
network: true
overview: 'Userlist is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email Marketing, Software-as-a-Service, Automation, Segmentation, and Webhook.


  The Userlist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Userlist''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Userlist API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: userlist-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 30.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Userlist Domain Security
  slug: userlist-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: userlist
tags:
- Email Marketing
- Software-as-a-Service
- Automation
- Segmentation
- Webhook
- Company
website: https://userlist.com/
---
