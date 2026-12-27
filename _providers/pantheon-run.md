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
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Pantheon Agentic Access
  operation_count: 24
  slug: pantheon-run-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The Ai API from Pantheon — 1 operation(s) for ai.
  name: Pantheon AI API
  slug: pantheon-run-ai-api
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The Chats API from Pantheon — 3 operation(s) for chats.
  name: Pantheon Chats API
  slug: pantheon-run-chats-api
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The Contacts API from Pantheon — 1 operation(s) for contacts.
  name: Pantheon Contacts API
  slug: pantheon-run-contacts-api
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The Deals API from Pantheon — 2 operation(s) for deals.
  name: Pantheon Deals API
  slug: pantheon-run-deals-api
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The Files API from Pantheon — 2 operation(s) for files.
  name: Pantheon Files API
  slug: pantheon-run-files-api
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The R API from Pantheon — 1 operation(s) for r.
  name: Pantheon R API
  slug: pantheon-run-r-api
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The Records API from Pantheon — 8 operation(s) for records.
  name: Pantheon Records API
  slug: pantheon-run-records-api
- baseURL: https://api.pantheon.run
  baseurl_source: declared
  description: The Usage API from Pantheon — 1 operation(s) for usage.
  name: Pantheon Usage API
  slug: pantheon-run-usage-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/pantheon-run/capabilities/pantheon-run-capability-edges.yml
  title: Pantheon Business Capability Map
  type: CapabilityMap
  url: capabilities/pantheon-run-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pantheon-run/agentic-access/pantheon-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pantheon-run-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pantheon-run/plans/pantheon-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pantheon-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pantheon-run/rules/pantheon-run-rules.yml
  title: ''
  type: Spectral
  url: rules/pantheon-run-rules.yml
- group: design
  href: https://artifacts.apis.io/pantheon-run/json-ld/pantheon-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pantheon-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/pantheon-run/vocabulary/pantheon-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pantheon-run-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pantheon-run/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pantheon-run/data-model/pantheon-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pantheon-run-data-model.yml
- group: design
  href: https://artifacts.apis.io/pantheon-run/conventions/pantheon-run-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pantheon-run-conventions.yml
- group: design
  href: https://artifacts.apis.io/pantheon-run/conventions/pantheon-run-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pantheon-run-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pantheon.run/policy/security
- group: design
  href: https://artifacts.apis.io/pantheon-run/errors/pantheon-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pantheon-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pantheon-run/conformance/pantheon-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pantheon-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pantheon-run/llms/pantheon-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pantheon-run-llms.txt
- group: other
  href: https://artifacts.apis.io/pantheon-run/hosts/pantheon-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pantheon-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/pantheon-run/vendors/pantheon-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pantheon-run-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pantheon.run/policy/security
- group: start
  title: ''
  type: Login
  url: https://app.pantheon.run/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pantheon.run/policy/developers
- group: company
  title: ''
  type: Blog
  url: https://pantheon.run/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pantheon.run/
- group: auth
  href: https://artifacts.apis.io/pantheon-run/authentication/pantheon-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pantheon-run-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pantheon-run/security/pantheon-run-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pantheon-run-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pantheon-run/security/pantheon-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantheon-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pantheon.run/
- group: docs
  title: ''
  type: Documentation
  url: https://pantheon.run/help
- group: commercial
  title: ''
  type: Pricing
  url: https://pantheon.run/policy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pantheon.run/policy/privacy
- group: company
  title: ''
  type: Careers
  url: https://pantheon.run/careers
created: '2026-11-20'
description: Pantheon is the Unified Inbox & CRM for Telegram, WhatsApp, iMessage, and X/Twitter contacts. It consolidates conversations across channels, automatically builds and updates contacts, companies, and deals, and provides cross‑channel identity management. The platform helps teams manage customer interactions, track relationships, and streamline communication across multiple messaging apps, enhancing productivity and customer engagement.
image: https://pantheon.run/opengraph-image-pwu6ef?7d63f2f11d0763e2
jsonld:
- class_count: 4
  name: Pantheon Run Context
  property_count: 8
  slug: pantheon-run-context
layout: provider
modified: '2026-11-20'
name: Pantheon
nav: Providers
network: true
overview: 'Pantheon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AI API, Chats API, Contacts API, and 5 more. Tagged areas include CRM, Messaging, Unified Inbox, Customer Engagement, and Communications.


  The Pantheon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pantheon''s developer surface includes engineering blog, API reference, authentication, documentation, pricing, and 24 more developer resources.'
plans:
- name: Pantheon Plans Pricing
  plan_count: 4
  slug: pantheon-run-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Pantheon API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 4
  slug: pantheon-run-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: 8.18
      facet: upsert
      mean: 7.06
      score: 88.9
      weight: 0.1
    base: 48.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 52.8
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: unknown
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
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 88.9
security:
- kind: authentication
  name: Pantheon Authentication
  slug: pantheon-run-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pantheon Domain Security
  slug: pantheon-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pantheon Trust Center
  slug: pantheon-run-trust-center
  summary_line: SOC 2, GDPR
slug: pantheon-run
tags:
- CRM
- Messaging
- Unified Inbox
- Customer Engagement
- Communications
website: https://pantheon.run/
---
