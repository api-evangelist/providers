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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fallax Agentic Access
  operation_count: 10
  slug: fallax-io-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.fallax.io/v1
  baseurl_source: declared
  description: The campaigns API from Fallax — 2 operation(s) for campaigns.
  name: Fallax Campaigns API
  slug: fallax-io-campaigns-api
- baseURL: https://api.fallax.io/v1
  baseurl_source: declared
  description: The events API from Fallax — 1 operation(s) for events.
  name: Fallax Events API
  slug: fallax-io-events-api
- baseURL: https://api.fallax.io/v1
  baseurl_source: declared
  description: The me API from Fallax — 1 operation(s) for me.
  name: Fallax Me API
  slug: fallax-io-me-api
- baseURL: https://api.fallax.io/v1
  baseurl_source: declared
  description: The people API from Fallax — 2 operation(s) for people.
  name: Fallax People API
  slug: fallax-io-people-api
- baseURL: https://api.fallax.io/v1
  baseurl_source: declared
  description: The reports API from Fallax — 1 operation(s) for reports.
  name: Fallax Reports API
  slug: fallax-io-reports-api
- baseURL: https://api.fallax.io/v1
  baseurl_source: declared
  description: The summary API from Fallax — 1 operation(s) for summary.
  name: Fallax Summary API
  slug: fallax-io-summary-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/fallax-io/capabilities/fallax-io-capability-edges.yml
  title: Fallax Business Capability Map
  type: CapabilityMap
  url: capabilities/fallax-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fallax-io/agentic-access/fallax-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fallax-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fallax-io/plans/fallax-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fallax-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fallax-io/rules/fallax-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fallax-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fallax-io/json-ld/fallax-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fallax-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fallax-io/vocabulary/fallax-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fallax-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fallax-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fallax-io/data-model/fallax-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fallax-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fallax.io/trust
- group: design
  href: https://artifacts.apis.io/fallax-io/errors/fallax-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fallax-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fallax-io/conformance/fallax-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fallax-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fallax-io/llms/fallax-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fallax-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fallax-io/well-known/fallax-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fallax-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fallax-io/hosts/fallax-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fallax-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/fallax-io/vendors/fallax-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fallax-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fallax.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://fallax.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fallax.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fallax.io/press
- group: start
  title: ''
  type: Login
  url: https://app.fallax.io/login
- group: company
  title: ''
  type: Blog
  url: https://fallax.io/blog
- group: auth
  href: https://artifacts.apis.io/fallax-io/authentication/fallax-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fallax-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fallax-io/security/fallax-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fallax-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fallax-io/security/fallax-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fallax-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fallax.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fallax.io/index.md
- group: commercial
  title: ''
  type: Pricing
  url: https://fallax.io/pricing.md
- group: start
  title: ''
  type: GettingStarted
  url: https://fallax.io/agent-instructions.md
- group: other
  title: ''
  type: Product
  url: https://fallax.io/phishing-simulation.md
created: '2026-11-07'
description: Fallax provides internal phishing simulation and security awareness training, delivering audit‑ready evidence for standards such as ISO 27001, SOC 2, NIS2, DORA, PCI DSS, and HIPAA. The platform injects simulated phishing emails directly into a customer’s Google Workspace or Microsoft 365 mailboxes, ensuring realistic testing without requiring sending domains or DNS changes. It offers a free tier for up to ten seats and transparent pricing thereafter, with features like real‑time click detection, detailed reporting, and compliance‑focused documentation.
image: https://fallax.io/og.png
json_schemas:
- name: Campaign
  property_count: 7
  slug: fallax-io-campaign
- name: EventPage
  property_count: 3
  slug: fallax-io-event-page
- name: PersonInput
  property_count: 8
  slug: fallax-io-person-input
- name: PersonPatch
  property_count: 8
  slug: fallax-io-person-patch
- name: Person
  property_count: 11
  slug: fallax-io-person
- name: PersonUpsert
  property_count: 12
  slug: fallax-io-person-upsert
- name: ReportPage
  property_count: 3
  slug: fallax-io-report-page
- name: Summary
  property_count: 6
  slug: fallax-io-summary
- name: Workspace
  property_count: 2
  slug: fallax-io-workspace
jsonld:
- class_count: 14
  name: Fallax Io Context
  property_count: 41
  slug: fallax-io-context
layout: provider
modified: '2026-11-07'
name: Fallax
nav: Providers
network: true
overview: 'Fallax publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Campaigns API, Events API, Me API, and 3 more. Tagged areas include Security, Awareness, Phishing, Compliance, and Software-as-a-Service.


  The Fallax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fallax''s developer surface includes engineering blog, authentication, documentation, pricing, getting-started guide, and 24 more developer resources.'
plans:
- name: Fallax Plans Pricing
  plan_count: 5
  slug: fallax-io-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Fallax API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: fallax-io-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 53.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 72.3
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Fallax Authentication
  slug: fallax-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fallax Domain Security
  slug: fallax-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fallax Trust Center
  slug: fallax-io-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: fallax-io-manage-people
  slug: fallax-io-manage-people
  url: https://artifacts.apis.io/fallax-io/skills/fallax-io-manage-people.md
slug: fallax-io
tags:
- Security
- Awareness
- Phishing
- Compliance
- Software-as-a-Service
- Company
website: https://fallax.io/
---
