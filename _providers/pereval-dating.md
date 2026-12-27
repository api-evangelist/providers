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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 3
  name: Pereval Dating API Agentic Access
  operation_count: 51
  slug: pereval-dating-agentic-access
  summary_line: 51 operations · 30 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: The Capabilities API from Pereval Dating API, for capabilities.
  name: Pereval Dating API Capabilities API
  slug: pereval-dating-capabilities-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: The Commerce API from Pereval Dating API, for commerce.
  name: Pereval Dating API Commerce API
  slug: pereval-dating-commerce-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: Pull events yourself — for platforms without a webhook URL and for recovery after an outage.
  name: Pereval Dating API Events API
  slug: pereval-dating-events-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: People from other apps who fit your user.
  name: Pereval Dating API Feed API
  slug: pereval-dating-feed-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: The Healthz API from Pereval Dating API, for healthz.
  name: Pereval Dating API Healthz API
  slug: pereval-dating-healthz-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: The Integration API from Pereval Dating API, for integration.
  name: Pereval Dating API Integration API
  slug: pereval-dating-integration-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: Languages the network translates profiles and messages into.
  name: Pereval Dating API Languages API
  slug: pereval-dating-languages-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: Likes and dislikes across apps; a mutual like creates a match that opens chat.
  name: Pereval Dating API Likes & matches API
  slug: pereval-dating-likes-matches-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: Model Context Protocol JSON-RPC 2.0 for AI agents. Same Bearer key as REST. POST /mcp uses Streamable HTTP, including modern 2026-07-28 discovery and legacy initialize. A separate anonymous POST /mcp/
  name: Pereval Dating API MCP API
  slug: pereval-dating-mcp-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: Push, update and remove your users' network profiles.
  name: Pereval Dating API Members API
  slug: pereval-dating-members-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: Text chat inside a match, machine-translated when the recipient doesn't speak the sender's language.
  name: Pereval Dating API Messages API
  slug: pereval-dating-messages-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: 'The network''s photo check for platforms without their own: the person takes it on a network page (consent, a requested gesture, a camera picture); the network compares the picture with each profile ph'
  name: Pereval Dating API Photo check API
  slug: pereval-dating-photo-check-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: The Readyz API from Pereval Dating API, for readyz.
  name: Pereval Dating API Readyz API
  slug: pereval-dating-readyz-api
- baseURL: https://api.pereval.dating
  baseurl_source: declared
  description: Blocks and reports. Reports reach the reported member's platform; serious ones suspend the member network-wide.
  name: Pereval Dating API Safety API
  slug: pereval-dating-safety-api
artifact_total: 29
asyncapis:
- description: ''
  name: Pereval Dating Webhooks
  slug: pereval-dating-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pereval-dating/capabilities/pereval-dating-capability-edges.yml
  title: Pereval Dating API Business Capability Map
  type: CapabilityMap
  url: capabilities/pereval-dating-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pereval-dating/agentic-access/pereval-dating-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pereval-dating-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pereval-dating/rules/pereval-dating-rules.yml
  title: ''
  type: Spectral
  url: rules/pereval-dating-rules.yml
- group: design
  href: https://artifacts.apis.io/pereval-dating/json-ld/pereval-dating-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pereval-dating-context.jsonld
- group: design
  href: https://artifacts.apis.io/pereval-dating/vocabulary/pereval-dating-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pereval-dating-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pereval-dating/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pereval-dating/asyncapi/pereval-dating-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pereval-dating-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pereval-dating/data-model/pereval-dating-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pereval-dating-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pereval-dating/changelog/pereval-dating-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pereval-dating-changelog.yml
- group: design
  href: https://artifacts.apis.io/pereval-dating/conventions/pereval-dating-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pereval-dating-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pereval-dating/authentication/pereval-dating-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pereval-dating-authentication.yml
- group: design
  href: https://artifacts.apis.io/pereval-dating/errors/pereval-dating-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pereval-dating-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pereval-dating/conformance/pereval-dating-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pereval-dating-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pereval-dating/llms/pereval-dating-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pereval-dating-llms.txt
- group: other
  href: https://artifacts.apis.io/pereval-dating/hosts/pereval-dating-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pereval-dating-hosts.yml
- group: build
  href: https://artifacts.apis.io/pereval-dating/packages/pereval-dating-packages.yml
  title: ''
  type: SDKs
  url: packages/pereval-dating-packages.yml
- group: build
  href: https://artifacts.apis.io/pereval-dating/packages/pereval-dating-packages.yml
  title: ''
  type: Packages
  url: packages/pereval-dating-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pereval.dating/en/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pereval.dating/en/docs/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://pereval.dating/ru/docs/quickstart/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pereval.dating`
- group: auth
  href: https://artifacts.apis.io/pereval-dating/security/pereval-dating-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pereval-dating-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pereval.dating/en/
- group: docs
  title: ''
  type: APIReference
  url: https://pereval.dating/openapi.yaml
- group: agent
  title: ''
  type: llms
  url: https://pereval.dating/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://pereval.dating/en/docs/
created: '2026-12-09'
description: Pereval is a cross‑platform dating network that connects independent dating apps, websites and bots, allowing users to see profiles from other services within their own app. The platform enables opt‑in data sharing, profile exchange, mutual likes, and messaging across participating services, while each platform retains control over its own user data and settings. Pereval provides an open API, SDKs, and documentation for integration, with optional paid services for advanced features.
image: https://pereval.dating/social/home-en.png
json_schemas:
- name: External1_Quote
  property_count: 11
  slug: pereval-dating-external1-quote
- name: MemberInput
  property_count: 18
  slug: pereval-dating-member-input
- name: Message
  property_count: 17
  slug: pereval-dating-message
- name: PhotoCheckInput
  property_count: 4
  slug: pereval-dating-photo-check-input
- name: PhotoCheck
  property_count: 14
  slug: pereval-dating-photo-check
- name: Profile
  property_count: 20
  slug: pereval-dating-profile
jsonld:
- class_count: 17
  name: Pereval Dating Context
  property_count: 90
  slug: pereval-dating-context
layout: provider
modified: '2026-12-09'
name: Pereval Dating API
nav: Providers
network: true
overview: 'Pereval Dating API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Capabilities API, Commerce API, Events API, and 11 more. Tagged areas include Dating, Cross-Platform, Integration, and Networks.


  The Pereval Dating API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Pereval Dating API''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, and 21 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Pereval Dating API API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 9
  slug: pereval-dating-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 43.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.83
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 57.6
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Pereval Dating API Authentication
  slug: pereval-dating-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pereval Dating API Domain Security
  slug: pereval-dating-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: pereval-dating-purchase-item
  slug: pereval-dating-purchase-item
  url: https://artifacts.apis.io/pereval-dating/skills/pereval-dating-purchase-item.md
- name: pereval-dating-send-and-read-messages
  slug: pereval-dating-send-and-read-messages
  url: https://artifacts.apis.io/pereval-dating/skills/pereval-dating-send-and-read-messages.md
- name: pereval-dating-upsert-and-activate-members
  slug: pereval-dating-upsert-and-activate-members
  url: https://artifacts.apis.io/pereval-dating/skills/pereval-dating-upsert-and-activate-members.md
slug: pereval-dating
tags:
- Dating
- Cross-Platform
- Integration
- Networks
website: https://pereval.dating/en/
---
