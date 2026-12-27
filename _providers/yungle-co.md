---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Yungle Agentic Access
  operation_count: 48
  slug: yungle-co-agentic-access
  summary_line: 48 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://yungle.co/api/v1
  baseurl_source: declared
  description: Who the key is and what it may do.
  name: Yungle Account API
  slug: yungle-co-account-api
- baseURL: https://yungle.co/api/v1
  baseurl_source: declared
  description: Durable, folder-structured spaces clients are invited into.
  name: Yungle Collections API
  slug: yungle-co-collections-api
- baseURL: https://yungle.co/api/v1
  baseurl_source: declared
  description: The workspace address book.
  name: Yungle Contacts API
  slug: yungle-co-contacts-api
- baseURL: https://yungle.co/api/v1
  baseurl_source: declared
  description: 'Getting bytes out: signed, resumable URLs for your own transfers and collections, and for links shared with you.'
  name: Yungle Downloads API
  slug: yungle-co-downloads-api
- baseURL: https://yungle.co/api/v1
  baseurl_source: declared
  description: One-off sends with an expiring link.
  name: Yungle Transfers API
  slug: yungle-co-transfers-api
- baseURL: https://yungle.co/api/v1
  baseurl_source: declared
  description: Public links that let other people send files into your collections.
  name: Yungle Upload requests API
  slug: yungle-co-upload-requests-api
- baseURL: https://yungle.co/api/v1
  baseurl_source: declared
  description: Events pushed to your URL, signed with `Yungle-Signature`, or kept for you to pull. See the Webhooks guide.
  name: Yungle Webhooks API
  slug: yungle-co-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Yungle Co Webhooks
  slug: yungle-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/yungle-co/capabilities/yungle-co-capability-edges.yml
  title: Yungle Business Capability Map
  type: CapabilityMap
  url: capabilities/yungle-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yungle-co/agentic-access/yungle-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yungle-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/yungle-co/plans/yungle-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yungle-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/rules/yungle-co-rules.yml
  title: ''
  type: Spectral
  url: rules/yungle-co-rules.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/json-ld/yungle-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yungle-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/yungle-co/vocabulary/yungle-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yungle-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/yungle-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/asyncapi/yungle-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/yungle-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/data-model/yungle-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yungle-co-data-model.yml
- group: build
  href: https://artifacts.apis.io/yungle-co/cli/yungle-co-cli.yml
  title: ''
  type: CLI
  url: cli/yungle-co-cli.yml
- group: operate
  href: https://artifacts.apis.io/yungle-co/changelog/yungle-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yungle-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/conventions/yungle-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yungle-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/conventions/yungle-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yungle-co-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://yungle.co/security
- group: auth
  href: https://artifacts.apis.io/yungle-co/authentication/yungle-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yungle-co-authentication.yml
- group: operate
  href: https://artifacts.apis.io/yungle-co/lifecycle/yungle-co-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yungle-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/lifecycle/yungle-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yungle-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/errors/yungle-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yungle-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yungle-co/conformance/yungle-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yungle-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yungle-co/llms/yungle-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yungle-co-llms.txt
- group: other
  href: https://artifacts.apis.io/yungle-co/a2a/yungle-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/yungle-co-a2a.yml
- group: auth
  href: https://artifacts.apis.io/yungle-co/well-known/yungle-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yungle-co-security.txt
- group: agent
  href: https://artifacts.apis.io/yungle-co/well-known/yungle-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yungle-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/yungle-co/hosts/yungle-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yungle-co-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yungle.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yungle.co/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://yungle.co/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://yungle.co/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.yungle.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://yungle.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yungle.co/quickstart
- group: auth
  href: https://artifacts.apis.io/yungle-co/security/yungle-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yungle-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/yungle-co/security/yungle-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yungle-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yungle-co/security/yungle-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yungle-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yungle.co/
- group: docs
  title: ''
  type: Documentation
  url: https://yungle.co/features/api
- group: docs
  title: ''
  type: APIReference
  url: https://yungle.co/features/api
- group: commercial
  title: ''
  type: Pricing
  url: https://yungle.co/pricing
- group: auth
  title: ''
  type: Security
  url: https://yungle.co/security
- group: other
  title: ''
  type: Sustainability
  url: https://yungle.co/sustainability
created: '2026-11-28'
description: Yungle provides a private, end‑to‑end encrypted file transfer service focused on sustainability and security. Users can send up to 10 GB without an account, with features like collections, vaults, and brandable domains. The platform runs on renewable hydropower, stores data in the EU, and offers API, CLI, and MCP integrations for developers and businesses.
image: https://yungle.co/og.png
json_schemas:
- name: Collection
  property_count: 13
  slug: yungle-co-collection
- name: DownloadLinks
  property_count: 10
  slug: yungle-co-download-links
- name: Me
  property_count: 3
  slug: yungle-co-me
- name: Transfer
  property_count: 15
  slug: yungle-co-transfer
- name: TransferSummary
  property_count: 15
  slug: yungle-co-transfer-summary
- name: UploadRequest
  property_count: 12
  slug: yungle-co-upload-request
jsonld:
- class_count: 24
  name: Yungle Co Context
  property_count: 89
  slug: yungle-co-context
layout: provider
modified: '2026-11-28'
name: Yungle
nav: Providers
network: true
overview: 'Yungle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Collections API, Contacts API, and 4 more. Tagged areas include File Transfer, End-to-End Encryption, Sustainability, and Developer Tools.


  The Yungle catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Yungle''s developer surface includes CLI, changelog, authentication, engineering blog, getting-started guide, documentation, API reference, and 33 more developer resources.'
plans:
- name: Yungle Plans Pricing
  plan_count: 3
  slug: yungle-co-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Yungle API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 2
  slug: yungle-co-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.03
  coverage:
    artifact_dirs: 30
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 66.7
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Yungle Authentication
  slug: yungle-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Yungle Domain Security
  slug: yungle-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yungle Vulnerability Disclosure
  slug: yungle-co-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Yungle Trust Center
  slug: yungle-co-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 1
skills:
- name: transfer-skill
  slug: transfer-skill
  url: https://artifacts.apis.io/yungle-co/skills/transfer-skill.md
slug: yungle-co
tags:
- File Transfer
- End-to-End Encryption
- Sustainability
- Developer Tools
website: https://yungle.co/
---
