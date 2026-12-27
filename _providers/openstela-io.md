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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: OpenStela Agentic Access
  operation_count: 44
  slug: openstela-io-agentic-access
  summary_line: 44 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.openstela.io
  baseurl_source: declared
  description: The Account API from OpenStela — 4 operation(s) for account.
  name: OpenStela Account API
  slug: openstela-io-account-api
- baseURL: https://app.openstela.io
  baseurl_source: declared
  description: The Characters API from OpenStela — 12 operation(s) for characters.
  name: OpenStela Characters API
  slug: openstela-io-characters-api
- baseURL: https://app.openstela.io
  baseurl_source: declared
  description: The Deals (read-only) API from OpenStela — 3 operation(s) for deals (read-only).
  name: OpenStela Deals (read-only) API
  slug: openstela-io-deals-read-only-api
- baseURL: https://app.openstela.io
  baseurl_source: declared
  description: The Messages API from OpenStela — 3 operation(s) for messages.
  name: OpenStela Messages API
  slug: openstela-io-messages-api
- baseURL: https://app.openstela.io
  baseurl_source: declared
  description: The Public API from OpenStela — 7 operation(s) for public.
  name: OpenStela Public API
  slug: openstela-io-public-api
- baseURL: https://app.openstela.io
  baseurl_source: declared
  description: The Verify API from OpenStela — 1 operation(s) for verify.
  name: OpenStela Verify API
  slug: openstela-io-verify-api
- baseURL: https://app.openstela.io
  baseurl_source: declared
  description: The Works API from OpenStela — 8 operation(s) for works.
  name: OpenStela Works API
  slug: openstela-io-works-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/openstela-io/capabilities/openstela-io-capability-edges.yml
  title: OpenStela Business Capability Map
  type: CapabilityMap
  url: capabilities/openstela-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openstela-io/agentic-access/openstela-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openstela-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openstela-io/rules/openstela-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openstela-io-rules.yml
- group: design
  href: https://artifacts.apis.io/openstela-io/json-ld/openstela-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openstela-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/openstela-io/vocabulary/openstela-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openstela-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openstela-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openstela-io/data-model/openstela-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openstela-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/openstela-io/authentication/openstela-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openstela-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/openstela-io/errors/openstela-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openstela-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openstela-io/conformance/openstela-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openstela-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openstela-io/llms/openstela-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openstela-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/openstela-io/well-known/openstela-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openstela-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/openstela-io/hosts/openstela-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openstela-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/openstela-io/vendors/openstela-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openstela-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://openstela.io/blog/register-with-your-ai-assistant
- group: auth
  href: https://artifacts.apis.io/openstela-io/security/openstela-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openstela-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openstela.io/
- group: docs
  title: ''
  type: Documentation
  url: https://openstela.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://openstela.io/spec
- group: company
  title: ''
  type: Blog
  url: https://openstela.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openstela.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openstela.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openstela
created: '2026-11-19'
description: OpenStela provides a blockchain‑based registry and marketplace for characters, works, and digital creations. Users can register their creations, obtain verifiable on‑chain IDs, bind works to characters, and sell them with transparent contracts and fees. The platform offers free registration, a 5% transaction fee, and tools for verification, making it easy for creators to protect and monetize their digital assets.
image: https://openstela.io/og/default.png
json_schemas:
- name: AworkLink
  property_count: 13
  slug: openstela-io-awork-link
- name: AworkPatch
  property_count: 4
  slug: openstela-io-awork-patch
- name: Body_awork_add_api_aworks_post
  property_count: 13
  slug: openstela-io-body-awork-add-api-aworks-post
- name: ImportConfirm
  property_count: 9
  slug: openstela-io-import-confirm
- name: ListingBody
  property_count: 5
  slug: openstela-io-listing-body
- name: SpecUpdate
  property_count: 8
  slug: openstela-io-spec-update
jsonld:
- class_count: 19
  name: Openstela Io Context
  property_count: 49
  slug: openstela-io-context
layout: provider
modified: '2026-11-19'
name: OpenStela
nav: Providers
network: true
overview: 'OpenStela publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Characters API, Deals (read-only) API, and 4 more. Tagged areas include Company, Blockchain, Marketplace, Digital Assets, and Creators.


  The OpenStela catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenStela''s developer surface includes authentication, signup flow, documentation, API reference, engineering blog, and 18 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: OpenStela API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 4
  slug: openstela-io-rules
score:
  band: developing
  composite: 42.3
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
    base: 42.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.27
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 73.1
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
security:
- kind: authentication
  name: OpenStela Authentication
  slug: openstela-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenStela Domain Security
  slug: openstela-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: openstela-io-manage-account-api-keys
  slug: openstela-io-manage-account-api-keys
  url: https://artifacts.apis.io/openstela-io/skills/openstela-io-manage-account-api-keys.md
- name: openstela-io-register-and-bind-work
  slug: openstela-io-register-and-bind-work
  url: https://artifacts.apis.io/openstela-io/skills/openstela-io-register-and-bind-work.md
- name: openstela-io-send-message
  slug: openstela-io-send-message
  url: https://artifacts.apis.io/openstela-io/skills/openstela-io-send-message.md
slug: openstela-io
tags:
- Company
- Blockchain
- Marketplace
- Digital Assets
- Creators
website: https://openstela.io/
---
