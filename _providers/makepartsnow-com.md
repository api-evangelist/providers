---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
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
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Make Parts Now Agentic Access
  operation_count: 29
  slug: makepartsnow-com-agentic-access
  summary_line: 29 operations · 18 acting
api_count: 1
apis:
- baseURL: https://makepartsnow.com/api/agent/v1
  baseurl_source: declared
  description: The agent API from Make Parts Now — 25 operation(s) for agent.
  name: Make Parts Now Agent API
  slug: makepartsnow-com-agent-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/makepartsnow-com/capabilities/makepartsnow-com-capability-edges.yml
  title: Make Parts Now Business Capability Map
  type: CapabilityMap
  url: capabilities/makepartsnow-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/makepartsnow-com/agentic-access/makepartsnow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/makepartsnow-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/rules/makepartsnow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/makepartsnow-com-rules.yml
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/json-ld/makepartsnow-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/makepartsnow-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/vocabulary/makepartsnow-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/makepartsnow-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/makepartsnow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/data-model/makepartsnow-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/makepartsnow-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/conventions/makepartsnow-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/makepartsnow-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/conventions/makepartsnow-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makepartsnow-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/makepartsnow-com/security/makepartsnow-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/makepartsnow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makepartsnow-com/authentication/makepartsnow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makepartsnow-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/errors/makepartsnow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/makepartsnow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/makepartsnow-com/conformance/makepartsnow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/makepartsnow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/makepartsnow-com/llms/makepartsnow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makepartsnow-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/makepartsnow-com/well-known/makepartsnow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/makepartsnow-com-security.txt
- group: agent
  href: https://artifacts.apis.io/makepartsnow-com/well-known/makepartsnow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makepartsnow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/makepartsnow-com/hosts/makepartsnow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makepartsnow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/makepartsnow-com/vendors/makepartsnow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/makepartsnow-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://makepartsnow.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makepartsnow
- group: start
  title: ''
  type: GettingStarted
  url: https://makepartsnow.com/developers#ai-assistants
- group: auth
  href: https://artifacts.apis.io/makepartsnow-com/security/makepartsnow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/makepartsnow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/makepartsnow-com/security/makepartsnow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makepartsnow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makepartsnow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://makepartsnow.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://makepartsnow.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://makepartsnow.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://makepartsnow.com/legal/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/makepartsnow-grok
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/makepartsnow-cursor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/makepartsnow-claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/makepartsnow-cline
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/makepartsnow-gemini
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/makepartsnow-openclaw
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/makepartsnow/makepartsnow-hermes
created: '2026-11-18'
description: Make Parts Now provides instant online quotes and ordering for custom 3D printed (SLS, FDM) and CNC machined parts. Users upload CAD files, select materials and finishes, and receive pricing and production timelines before checkout. The service ships across the US with free ground shipping on orders over $50, handling a range of materials including nylon, TPU, aluminum, and brass, and supports export-controlled data compliance.
image: https://makepartsnow.com/opengraph-image?5258afe1047eab74
json_schemas:
- name: AccountIn
  property_count: 6
  slug: makepartsnow-com-account-in
- name: AccountPatch
  property_count: 5
  slug: makepartsnow-com-account-patch
- name: CheckoutLink
  property_count: 5
  slug: makepartsnow-com-checkout-link
- name: ClientEventsIn
  property_count: 3
  slug: makepartsnow-com-client-events-in
- name: QuoteIn
  property_count: 6
  slug: makepartsnow-com-quote-in
- name: QuoteView
  property_count: 24
  slug: makepartsnow-com-quote-view
jsonld:
- class_count: 16
  name: Makepartsnow Com Context
  property_count: 67
  slug: makepartsnow-com-context
layout: provider
modified: '2026-11-18'
name: Make Parts Now
nav: Providers
network: true
overview: 'Make Parts Now publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Manufacturing, 3D Printing, CNC Machining, Custom Parts, and E-Commerce.


  The Make Parts Now catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Make Parts Now''s developer surface includes authentication, getting-started guide, documentation, and 33 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Make Parts Now API Rules
  rule_count: 37
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 4
  slug: makepartsnow-com-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.36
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
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/makepartsnow-com/makepartsnow-com-2026-12-08T225842.png
security:
- kind: authentication
  name: Make Parts Now Authentication
  slug: makepartsnow-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Make Parts Now Domain Security
  slug: makepartsnow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Make Parts Now Vulnerability Disclosure
  slug: makepartsnow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: makepartsnow-com-create-quote-workflow
  slug: makepartsnow-com-create-quote-workflow
  url: https://artifacts.apis.io/makepartsnow-com/skills/makepartsnow-com-create-quote-workflow.md
slug: makepartsnow-com
tags:
- Manufacturing
- 3D Printing
- CNC Machining
- Custom Parts
- E-Commerce
website: https://makepartsnow.com/
---
