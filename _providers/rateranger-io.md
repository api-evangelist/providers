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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Rate Ranger Agentic Access
  operation_count: 2
  slug: rateranger-io-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.rateranger.io
  baseurl_source: declared
  description: The Agent API from Rate Ranger — 2 operation(s) for agent.
  name: Rate Ranger Agent API
  slug: rateranger-io-agent-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/rateranger-io/capabilities/rateranger-io-capability-edges.yml
  title: Rate Ranger Business Capability Map
  type: CapabilityMap
  url: capabilities/rateranger-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rateranger-io/agentic-access/rateranger-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rateranger-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rateranger-io/rules/rateranger-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rateranger-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rateranger-io/json-ld/rateranger-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rateranger-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/rateranger-io/vocabulary/rateranger-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rateranger-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rateranger-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rateranger-io/data-model/rateranger-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rateranger-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/rateranger-io/security/rateranger-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rateranger-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/rateranger-io/errors/rateranger-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rateranger-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rateranger-io/conformance/rateranger-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rateranger-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rateranger-io/llms/rateranger-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rateranger-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/rateranger-io/well-known/rateranger-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rateranger-io-security.txt
- group: auth
  href: https://artifacts.apis.io/rateranger-io/well-known/rateranger-io-rateranger-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rateranger-io-rateranger-security.txt
- group: agent
  href: https://artifacts.apis.io/rateranger-io/well-known/rateranger-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rateranger-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/rateranger-io/hosts/rateranger-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rateranger-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/rateranger-io/vendors/rateranger-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rateranger-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://rateranger.io/support/
- group: auth
  href: https://artifacts.apis.io/rateranger-io/security/rateranger-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rateranger-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rateranger-io/security/rateranger-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rateranger-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rateranger.io/
- group: company
  title: ''
  type: Blog
  url: https://rateranger.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rateranger.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rateranger.io/terms/
created: '2026-11-22'
description: Rate Ranger is a free hotel price monitoring service that watches your hotel bookings and notifies you via email when the price drops, allowing you to rebook at a lower rate. The platform operates without requiring an account, payment information, or personal data beyond your email and booking details, which are stored securely and deleted after checkout. It earns revenue only through commissions from booking platforms when users rebook through provided links, ensuring the service remains free for users.
image: https://www.rateranger.io/og-image.png
json_schemas:
- name: AgentBatchSubmission
  property_count: 3
  slug: rateranger-io-agent-batch-submission
jsonld:
- class_count: 5
  name: Rateranger Io Context
  property_count: 23
  slug: rateranger-io-context
layout: provider
modified: '2026-11-22'
name: Rate Ranger
nav: Providers
network: true
overview: 'Rate Ranger publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Hotels, Price Monitoring, Email Notifications, and Travel.


  The Rate Ranger catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rate Ranger''s developer surface includes support, engineering blog, and 21 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Rate Ranger API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: rateranger-io-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.3
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 13.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Rate Ranger Domain Security
  slug: rateranger-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rate Ranger Vulnerability Disclosure
  slug: rateranger-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: bookings
  slug: rateranger-io-bookings
  url: https://artifacts.apis.io/rateranger-io/skills/rateranger-io-bookings.md
slug: rateranger-io
tags:
- Hotels
- Price Monitoring
- Email Notifications
- Travel
website: https://rateranger.io/
---
