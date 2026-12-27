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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Muse Agentic Access
  operation_count: 27
  slug: muse-space-agentic-access
  summary_line: 27 operations · 18 acting
api_count: 1
apis:
- baseURL: https://muse.space
  baseurl_source: declared
  description: Tools that look and change nothing.
  name: Muse Read API
  slug: muse-space-read-api
- baseURL: https://muse.space
  baseurl_source: declared
  description: Tools that change or send something. Off until a person turns them on.
  name: Muse Write API
  slug: muse-space-write-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/muse-space/capabilities/muse-space-capability-edges.yml
  title: Muse Business Capability Map
  type: CapabilityMap
  url: capabilities/muse-space-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/muse-space/agentic-access/muse-space-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/muse-space-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/muse-space/rules/muse-space-rules.yml
  title: ''
  type: Spectral
  url: rules/muse-space-rules.yml
- group: design
  href: https://artifacts.apis.io/muse-space/json-ld/muse-space-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/muse-space-context.jsonld
- group: design
  href: https://artifacts.apis.io/muse-space/vocabulary/muse-space-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/muse-space-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/muse-space/data-model/muse-space-data-model.yml
  title: ''
  type: DataModel
  url: data-model/muse-space-data-model.yml
- group: design
  href: https://artifacts.apis.io/muse-space/errors/muse-space-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/muse-space-problem-types.yml
- group: design
  href: https://artifacts.apis.io/muse-space/conformance/muse-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/muse-space-conformance.yml
- group: agent
  href: https://artifacts.apis.io/muse-space/llms/muse-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muse-space-llms.txt
- group: auth
  href: https://artifacts.apis.io/muse-space/well-known/muse-space-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/muse-space-security.txt
- group: agent
  href: https://artifacts.apis.io/muse-space/well-known/muse-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/muse-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/muse-space/hosts/muse-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muse-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/muse-space/vendors/muse-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/muse-space-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://muse.space/login
- group: auth
  href: https://artifacts.apis.io/muse-space/authentication/muse-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/muse-space-authentication.yml
- group: auth
  href: https://artifacts.apis.io/muse-space/security/muse-space-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/muse-space-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/muse-space/security/muse-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muse-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muse.space/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muse.space/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://muse.space/terms
- group: docs
  title: ''
  type: Documentation
  url: https://muse.space/guides
- group: docs
  title: ''
  type: APIReference
  url: https://muse.space/mcp
- group: auth
  title: ''
  type: Security
  url: https://muse.space/.well-known/security.txt
created: '2026-11-18'
description: Muse provides an AI‑assisted service that extracts dates from family‑related emails and automatically adds them to a shared calendar. Users connect their email accounts (iCloud, Gmail, Fastmail, Yahoo) and Muse reads event details, creates calendar entries with reminders, and updates them when changes occur. The platform supports multiple AI agents (Claude, ChatGPT) and offers a no‑card‑required free tier for up to three connectors, focusing on privacy‑first handling of personal data.
image: https://muse.space/social/dates.png
json_schemas:
- name: calendar_find_free_time_input
  property_count: 8
  slug: muse-space-calendar-find-free-time-input
- name: contacts_create_input
  property_count: 12
  slug: muse-space-contacts-create-input
- name: contacts_read_output
  property_count: 14
  slug: muse-space-contacts-read-output
- name: contacts_update_input
  property_count: 12
  slug: muse-space-contacts-update-input
- name: events_poll_output
  property_count: 2
  slug: muse-space-events-poll-output
- name: mail_search_input
  property_count: 11
  slug: muse-space-mail-search-input
jsonld:
- class_count: 52
  name: Muse Space Context
  property_count: 106
  slug: muse-space-context
layout: provider
modified: '2026-11-18'
name: Muse
nav: Providers
network: true
overview: 'Muse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Read API and Write API. Tagged areas include Company, Artificial Intelligence, Calendar, Email, and Privacy.


  The Muse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Muse''s developer surface includes authentication, documentation, API reference, and 20 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Muse API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: muse-space-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.6
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 24.4
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Muse Authentication
  slug: muse-space-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Muse Domain Security
  slug: muse-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Muse Vulnerability Disclosure
  slug: muse-space-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: muse-space
tags:
- Company
- Artificial Intelligence
- Calendar
- Email
- Privacy
website: https://muse.space/
---
