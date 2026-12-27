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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: notanATS Agentic Access
  operation_count: 35
  slug: notanats-com-agentic-access
  summary_line: 35 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The Agent API — candidates API from notanATS — 3 operation(s) for agent api — candidates.
  name: notanATS Agent API — candidates API
  slug: notanats-com-agent-api-candidates-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The Agent API — directory API from notanATS — 2 operation(s) for agent api — directory.
  name: notanATS Agent API — directory API
  slug: notanats-com-agent-api-directory-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The Agent API — positions API from notanATS — 5 operation(s) for agent api — positions.
  name: notanATS Agent API — positions API
  slug: notanats-com-agent-api-positions-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The Agent API — proposals API from notanATS — 2 operation(s) for agent api — proposals.
  name: notanATS Agent API — proposals API
  slug: notanats-com-agent-api-proposals-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The Credential management — manager session API from notanATS — 4 operation(s) for credential management — manager session.
  name: notanATS Credential management — manager session API
  slug: notanats-com-credential-management-manager-session-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The Legacy /api/v1 — data reads API from notanATS — 3 operation(s) for legacy /api/v1 — data reads.
  name: notanATS Legacy /api/v1 — data reads API
  slug: notanats-com-legacy-api-v1-data-reads-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The OAuth — admin review API from notanATS — 4 operation(s) for oauth — admin review.
  name: notanATS OAuth — admin review API
  slug: notanats-com-oauth-admin-review-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The OAuth — discovery API from notanATS — 4 operation(s) for oauth — discovery.
  name: notanATS OAuth — discovery API
  slug: notanats-com-oauth-discovery-api
- baseURL: https://notanats.com
  baseurl_source: declared
  description: The OAuth — flow API from notanATS — 4 operation(s) for oauth — flow.
  name: notanATS OAuth — flow API
  slug: notanats-com-oauth-flow-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/notanats-com/capabilities/notanats-com-capability-edges.yml
  title: notanATS Business Capability Map
  type: CapabilityMap
  url: capabilities/notanats-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/notanats-com/agentic-access/notanats-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notanats-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/notanats-com/plans/notanats-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notanats-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notanats-com/rules/notanats-com-rules.yml
  title: ''
  type: Spectral
  url: rules/notanats-com-rules.yml
- group: design
  href: https://artifacts.apis.io/notanats-com/json-ld/notanats-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notanats-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/notanats-com/vocabulary/notanats-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notanats-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/notanats-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/notanats-com/data-model/notanats-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notanats-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/notanats-com/conventions/notanats-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/notanats-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/notanats-com/conventions/notanats-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notanats-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://notanats.com/security
- group: design
  href: https://artifacts.apis.io/notanats-com/errors/notanats-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/notanats-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/notanats-com/conformance/notanats-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notanats-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/notanats-com/llms/notanats-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notanats-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/notanats-com/well-known/notanats-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notanats-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/notanats-com/hosts/notanats-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notanats-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/notanats-com/vendors/notanats-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notanats-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notanats.com/terms
- group: auth
  title: ''
  type: Security
  url: https://notanats.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notanats.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://notanats.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://notanats.com/docs/composio
- group: company
  title: ''
  type: Blog
  url: https://notanats.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://notanats.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/notanats-com/authentication/notanats-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notanats-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/notanats-com/security/notanats-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/notanats-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/notanats-com/security/notanats-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/notanats-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/notanats-com/security/notanats-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notanats-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notanats.com/
created: '2026-11-19'
description: notanATS is a screening framework that enables hiring managers and their agents to define screening criteria once and automatically evaluate applicants against those definitions. The platform provides a customizable interview workflow, fairness monitoring with EEOC compliance, and tools for agents to interact with candidates through guided chat scenarios. It aims to simplify and reimagine the screening part of hiring, reducing manual effort and improving candidate matching.
jsonld:
- class_count: 4
  name: Notanats Com Context
  property_count: 22
  slug: notanats-com-context
layout: provider
modified: '2026-11-19'
name: notanATS
nav: Providers
network: true
overview: 'notanATS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API — candidates API, Agent API — directory API, Agent API — positions API, and 6 more. Tagged areas include Screening, Hiring, Hiring Managers, Agents, and AI Screening.


  The notanATS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  notanATS''s developer surface includes pricing, documentation, engineering blog, API reference, authentication, and 24 more developer resources.'
plans:
- name: notanATS Plans Pricing
  plan_count: 1
  slug: notanats-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: notanATS API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 7
  slug: notanats-com-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 60.5
    developer_ergonomics: 32.0
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: notanATS Authentication
  slug: notanats-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: notanATS Domain Security
  slug: notanats-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: notanATS Vulnerability Disclosure
  slug: notanats-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: notanATS Trust Center
  slug: notanats-com-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 4
skills:
- name: notanats-com-create-and-activate-position
  slug: notanats-com-create-and-activate-position
  url: https://artifacts.apis.io/notanats-com/skills/notanats-com-create-and-activate-position.md
- name: notanats-com-oauth-flow
  slug: notanats-com-oauth-flow
  url: https://artifacts.apis.io/notanats-com/skills/notanats-com-oauth-flow.md
- name: notanats-com-process-candidate
  slug: notanats-com-process-candidate
  url: https://artifacts.apis.io/notanats-com/skills/notanats-com-process-candidate.md
- name: notanats-com-review-oauth-connection
  slug: notanats-com-review-oauth-connection
  url: https://artifacts.apis.io/notanats-com/skills/notanats-com-review-oauth-connection.md
slug: notanats-com
tags:
- Screening
- Hiring
- Hiring Managers
- Agents
- AI Screening
website: https://notanats.com/
---
