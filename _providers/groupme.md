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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: REST + JSON API for GroupMe groups, memberships, messages, chats, likes, blocks, users, and bots, plus a Bayeux push service and bot webhook callbacks.
  name: GroupMe API v3
  slug: groupme-api-v3
- baseURL: https://api.groupme.com
  baseurl_source: declared
  description: GroupMe API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: GroupMe API
  slug: groupme-api
artifact_total: 14
asyncapis:
- description: ''
  name: Groupme Push Webhooks
  slug: groupme-push-webhooks
- description: ''
  name: Groupme Webhooks
  slug: groupme-webhooks
common:
- group: design
  href: https://artifacts.apis.io/groupme/rules/groupme-rules.yml
  title: ''
  type: Spectral
  url: rules/groupme-rules.yml
- group: design
  href: https://artifacts.apis.io/groupme/json-ld/groupme-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groupme-context.jsonld
- group: design
  href: https://artifacts.apis.io/groupme/vocabulary/groupme-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groupme-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/groupme/asyncapi/groupme-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/groupme-webhooks.yml
- group: other
  href: https://artifacts.apis.io/groupme/hosts/groupme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groupme-hosts.yml
- group: build
  href: https://artifacts.apis.io/groupme/integrations/groupme-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/groupme-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/groupme/vendors/groupme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groupme-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://groupme.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.groupme.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/groupme
- group: company
  title: ''
  type: Blog
  url: https://groupme.com/updates
- group: company
  title: ''
  type: Website
  url: https://groupme.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.groupme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.groupme.com/docs/v3
- group: docs
  title: ''
  type: APIReference
  url: https://dev.groupme.com/docs/v3
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.groupme.com/tutorials/oauth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groupme.com/en-US/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groupme.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://web.groupme.com
- group: auth
  href: https://artifacts.apis.io/groupme/authentication/groupme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/groupme-authentication.yml
- group: design
  href: https://artifacts.apis.io/groupme/conventions/groupme-conventions.yml
  title: ''
  type: Conventions
  url: conventions/groupme-conventions.yml
- group: design
  href: https://artifacts.apis.io/groupme/conventions/groupme-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/groupme-conventions.yml
- group: design
  href: https://artifacts.apis.io/groupme/errors/groupme-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groupme-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groupme/asyncapi/groupme-push-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/groupme-push-webhooks.yml
- group: design
  href: https://artifacts.apis.io/groupme/data-model/groupme-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groupme-data-model.yml
- group: design
  href: https://artifacts.apis.io/groupme/lifecycle/groupme-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/groupme-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/groupme/conformance/groupme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groupme-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groupme/mcp/groupme-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/groupme-mcp.yml
- group: agent
  href: https://artifacts.apis.io/groupme/well-known/groupme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groupme-well-known.yml
- group: auth
  href: https://artifacts.apis.io/groupme/security/groupme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupme-domain-security.yml
coverage:
  checked: '2026-12-09'
  detail: Developer documentation is HTML without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://dev.groupme.com/docs/v3
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: GroupMe is a group messaging application, owned by Microsoft, that lets people chat in named groups and direct conversations across iOS, Android, and the web, including over SMS. For developers, GroupMe publishes the GroupMe API v3 — a REST + JSON API at https://api.groupme.com/v3 authenticated with a per-user access token in the X-Access-Token header. The API covers groups and former groups, memberships and nicknames, group and direct messages with attachments, likes, blocks, user profiles, and bots. A Bayeux/Faye push service delivers realtime message and typing events, and bots receive HTTP webhook callbacks for every group message. GroupMe was surfaced as a portfolio company of Thrive Capital and enriched here from its public developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/groupme.png
json_schemas:
- name: GetGroupsIdResponse
  property_count: 11
  slug: groupme-get-groups-id-response
- name: GetGroupsResponse
  property_count: 11
  slug: groupme-get-groups-response
- name: PostBotsPostResponse
  property_count: 11
  slug: groupme-post-bots-post-response
- name: PostGroupsGroupidMessagesRequest
  property_count: 3
  slug: groupme-post-groups-groupid-messages-request
- name: PostGroupsGroupidMessagesResponse
  property_count: 11
  slug: groupme-post-groups-groupid-messages-response
- name: PostUsersUpdateRequest
  property_count: 4
  slug: groupme-post-users-update-request
jsonld:
- class_count: 28
  name: Groupme Context
  property_count: 51
  slug: groupme-context
layout: provider
modified: '2026-10-06'
name: GroupMe
nav: Providers
network: true
overview: 'GroupMe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Messaging, Chat, and Bots.


  The GroupMe catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GroupMe''s developer surface includes support, engineering blog, documentation, API reference, getting-started guide, signup flow, authentication, and 23 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GroupMe API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: groupme-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 36.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 32.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groupme/groupme-2026-07-25T220348.png
security:
- kind: authentication
  name: GroupMe Authentication
  slug: groupme-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: GroupMe Domain Security
  slug: groupme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: groupme
tags:
- Company
- Consumer
- Messaging
- Chat
- Bots
- Group Messaging
- Communications
- Social
website: https://groupme.com
---
