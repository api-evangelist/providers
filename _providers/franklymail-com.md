---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
- description: API reference for FranklyMail services, including Agentic Inbox, management, Drive access, and MCP.
  name: FranklyMail API
  slug: franklymail-api
- description: 'FranklyMail API as documented publicly: 38 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: FranklyMail API
  slug: franklymail-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/franklymail-com/capabilities/franklymail-com-capability-edges.yml
  title: FranklyMail Business Capability Map
  type: CapabilityMap
  url: capabilities/franklymail-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/franklymail-com/plans/franklymail-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/franklymail-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/franklymail-com/rules/franklymail-com-rules.yml
  title: ''
  type: Spectral
  url: rules/franklymail-com-rules.yml
- group: design
  href: https://artifacts.apis.io/franklymail-com/json-ld/franklymail-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/franklymail-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/franklymail-com/vocabulary/franklymail-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/franklymail-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/franklymail-com/data-model/franklymail-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/franklymail-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/franklymail-com/changelog/franklymail-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/franklymail-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/franklymail-com/authentication/franklymail-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/franklymail-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/franklymail-com/conformance/franklymail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/franklymail-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/franklymail-com/llms/franklymail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/franklymail-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/franklymail-com/well-known/franklymail-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/franklymail-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/franklymail-com/hosts/franklymail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/franklymail-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://franklymail.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://franklymail.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://franklymail.com/pricing
- group: start
  title: ''
  type: Login
  url: https://franklymail.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://franklymail.com/guides
- group: company
  title: ''
  type: Blog
  url: https://franklymail.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://franklymail.com/guides/jmap
- group: auth
  href: https://artifacts.apis.io/franklymail-com/security/franklymail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/franklymail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://franklymail.com/
coverage:
  checked: '2026-11-09'
  detail: API reference pages are HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://franklymail.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Email on your own domain for individuals, families and teams. Unlimited mailboxes, Calendar, Meet and Drive included. $9 a year, with no per-person fees. FranklyMail provides a simple, privacy‑focused email service that lets you own your address and manage it with modern collaboration tools. The platform emphasizes security, low cost, and ease of use for personal and small‑team communication.
image: https://franklymail.com/brand/og-banner-1200x630.png
json_schemas:
- name: PostAliasesRequest
  property_count: 3
  slug: franklymail-com-post-aliases-request
- name: PostApiMailboxesMailboxidRequest
  property_count: 4
  slug: franklymail-com-post-api-mailboxes-mailboxid-request
- name: PostApiV1DraftsRequest
  property_count: 9
  slug: franklymail-com-post-api-v1-drafts-request
- name: PostApiV1MailboxesIdMessagesMessageidMoveRequest
  property_count: 2
  slug: franklymail-com-post-api-v1-mailboxes-id-messages-messageid-move-request
- name: PostMailboxesIdImportRequest
  property_count: 4
  slug: franklymail-com-post-mailboxes-id-import-request
- name: PostMailboxesRequest
  property_count: 5
  slug: franklymail-com-post-mailboxes-request
jsonld:
- class_count: 17
  name: Franklymail Com Context
  property_count: 28
  slug: franklymail-com-context
layout: provider
modified: '2026-11-08'
name: FranklyMail
nav: Providers
network: true
overview: 'FranklyMail is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Collaboration, Software-as-a-Service, Small Business, and Privacy.


  The FranklyMail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FranklyMail''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: FranklyMail Plans Pricing
  plan_count: 1
  slug: franklymail-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: FranklyMail API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: franklymail-com-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 35.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.1
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 36.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/franklymail-com/franklymail-com-2026-12-08T210714.png
security:
- kind: authentication
  name: FranklyMail Authentication
  slug: franklymail-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FranklyMail Domain Security
  slug: franklymail-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: franklymail-com
tags:
- Email
- Collaboration
- Software-as-a-Service
- Small Business
- Privacy
website: https://franklymail.com/
---
