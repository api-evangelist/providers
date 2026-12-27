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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Fieldstub Agentic Access
  operation_count: 15
  slug: fieldstub-com-agentic-access
  summary_line: 15 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.fieldstub.com/v1
  baseurl_source: declared
  description: Capture links. The link is the credential for the field.
  name: Fieldstub Links API
  slug: fieldstub-com-links-api
- baseURL: https://app.fieldstub.com/v1
  baseurl_source: declared
  description: Procore projects and their budget codes.
  name: Fieldstub Projects API
  slug: fieldstub-com-projects-api
- baseURL: https://app.fieldstub.com/v1
  baseurl_source: declared
  description: Extra work records, before and after they reach Procore.
  name: Fieldstub Tickets API
  slug: fieldstub-com-tickets-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/fieldstub-com/capabilities/fieldstub-com-capability-edges.yml
  title: Fieldstub Business Capability Map
  type: CapabilityMap
  url: capabilities/fieldstub-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fieldstub-com/agentic-access/fieldstub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fieldstub-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fieldstub-com/plans/fieldstub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fieldstub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fieldstub-com/rules/fieldstub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fieldstub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fieldstub-com/json-ld/fieldstub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fieldstub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fieldstub-com/vocabulary/fieldstub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fieldstub-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fieldstub-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fieldstub-com/data-model/fieldstub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fieldstub-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fieldstub-com/conventions/fieldstub-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fieldstub-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fieldstub.com/security
- group: auth
  href: https://artifacts.apis.io/fieldstub-com/authentication/fieldstub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fieldstub-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fieldstub-com/errors/fieldstub-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fieldstub-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fieldstub-com/conformance/fieldstub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fieldstub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fieldstub-com/llms/fieldstub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fieldstub-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/fieldstub-com/well-known/fieldstub-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fieldstub-com-security.txt
- group: agent
  href: https://artifacts.apis.io/fieldstub-com/well-known/fieldstub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fieldstub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fieldstub-com/hosts/fieldstub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fieldstub-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fieldstub.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://fieldstub.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fieldstub.com/privacy/
- group: auth
  href: https://artifacts.apis.io/fieldstub-com/security/fieldstub-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fieldstub-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fieldstub-com/security/fieldstub-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fieldstub-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fieldstub-com/security/fieldstub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fieldstub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fieldstub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fieldstub.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://fieldstub.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://fieldstub.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://fieldstub.com/pricing/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fieldstub.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://app.fieldstub.com/v1/openapi.json
  - status: 401
    url: https://app.fieldstub.com/mcp
  - status: 200
    url: https://fieldstub.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Fieldstub provides a no‑login, browser‑based solution for capturing time‑and‑materials tickets on construction sites and automatically syncing them as Change Events in Procore. The service lets field crews scan a QR code, submit work details, photos, and signatures, which are then routed through budget codes and written into Procore without requiring a Procore seat. It offers a free tier for small projects and paid plans for larger teams, aiming to streamline extra‑work billing and improve project financial visibility.
image: https://fieldstub.com/og.png
json_schemas:
- name: TicketInput
  property_count: 10
  slug: fieldstub-com-ticket-input
- name: Ticket
  property_count: 23
  slug: fieldstub-com-ticket
jsonld:
- class_count: 8
  name: Fieldstub Com Context
  property_count: 43
  slug: fieldstub-com-context
layout: provider
modified: '2026-11-07'
name: Fieldstub
nav: Providers
network: true
overview: 'Fieldstub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Links API, Projects API, and Tickets API. Tagged areas include Construction, Field Service Management, Procore Integration, Time and Materials, and No-Login.


  The Fieldstub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fieldstub''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 24 more developer resources.'
plans:
- name: Fieldstub Plans Pricing
  plan_count: 2
  slug: fieldstub-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Fieldstub API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: fieldstub-com-rules
score:
  band: developing
  composite: 52.2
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
    base: 49.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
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
  name: Fieldstub Authentication
  slug: fieldstub-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fieldstub Domain Security
  slug: fieldstub-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fieldstub Vulnerability Disclosure
  slug: fieldstub-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fieldstub Trust Center
  slug: fieldstub-com-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: fieldstub-com-main
  slug: fieldstub-com-main
  url: https://artifacts.apis.io/fieldstub-com/skills/fieldstub-com-main.md
slug: fieldstub-com
tags:
- Construction
- Field Service Management
- Procore Integration
- Time and Materials
- No-Login
website: https://fieldstub.com/
---
