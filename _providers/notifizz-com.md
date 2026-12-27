---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    agent_skills: documented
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
    idempotency: documented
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
  score: 36.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Notifizz provides SDKs for integration; no public REST API is documented.
  name: Notifizz API
  slug: notifizz-api
- baseURL: https://api.notifizz.com
  baseurl_source: declared
  description: Notifizz API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Notifizz API
  slug: notifizz-com-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/notifizz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/notifizz-com/plans/notifizz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notifizz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notifizz-com/rules/notifizz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/notifizz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/notifizz-com/json-ld/notifizz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notifizz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/notifizz-com/vocabulary/notifizz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notifizz-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/notifizz-com/data-model/notifizz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notifizz-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/notifizz-com/changelog/notifizz-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/notifizz-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/notifizz-com/conventions/notifizz-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/notifizz-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/notifizz-com/conventions/notifizz-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notifizz-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/notifizz-com/authentication/notifizz-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notifizz-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/notifizz-com/conformance/notifizz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notifizz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notifizz-com/llms/notifizz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notifizz-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/notifizz-com/well-known/notifizz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notifizz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/notifizz-com/hosts/notifizz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notifizz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/notifizz-com/vendors/notifizz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notifizz-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notifizz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://notifizz.com/solutions/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://notifizz.com/docs/quickstart/tutorial
- group: auth
  href: https://artifacts.apis.io/notifizz-com/security/notifizz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notifizz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notifizz.com
- group: docs
  title: ''
  type: Documentation
  url: https://notifizz.com/docs
- group: company
  title: ''
  type: About
  url: https://notifizz.com/about
- group: company
  title: ''
  type: Blog
  url: https://notifizz.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://notifizz.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notifizz.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notifizz.com/privacy
coverage:
  checked: '2026-12-15'
  detail: Provider documentation lists SDKs only and no public REST API spec.
  evidence:
  - status: 404
    url: https://api.notifizz.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Notifizz is a European AI‑native notification platform that enables SaaS teams to orchestrate email, in‑app notifications and web‑push. It provides a real‑time notification center, event‑driven marketing tools, and a privacy‑friendly architecture that keeps customer data on the client side. The service is delivered via official SDKs for Node.js, Java and PHP, and the platform emphasizes AI‑driven personalization, analytics, and compliance with European data protection standards. No public REST API is offered; integration is through the provided SDKs.
image: https://notifizz.com/themes/notifizz/og/home.jpg
json_schemas:
- name: PostV1AddressesEraseRequest
  property_count: 2
  slug: notifizz-com-post-v1-addresses-erase-request
- name: PostV1AddressesEraseResponse
  property_count: 1
  slug: notifizz-com-post-v1-addresses-erase-response
- name: PostV1AddressesExportRequest
  property_count: 2
  slug: notifizz-com-post-v1-addresses-export-request
- name: PostV1SubjectsExportByExternalIdRequest
  property_count: 2
  slug: notifizz-com-post-v1-subjects-export-by-external-id-request
- name: PostV1UsersAuthRequest
  property_count: 1
  slug: notifizz-com-post-v1-users-auth-request
jsonld:
- class_count: 5
  name: Notifizz Com Context
  property_count: 5
  slug: notifizz-com-context
layout: provider
modified: '2026-12-06'
name: Notifizz
nav: Providers
network: true
overview: 'Notifizz is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Notification, Artificial Intelligence, Email, In-App Messaging, and Developer Tools.


  The Notifizz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Notifizz''s developer surface includes changelog, authentication, getting-started guide, documentation, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Notifizz Plans Pricing
  plan_count: 4
  slug: notifizz-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Notifizz API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: notifizz-com-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.03
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Notifizz Authentication
  slug: notifizz-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Notifizz Domain Security
  slug: notifizz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notifizz-com
tags:
- Notification
- Artificial Intelligence
- Email
- In-App Messaging
- Developer Tools
- Analytics
website: https://notifizz.com
---
