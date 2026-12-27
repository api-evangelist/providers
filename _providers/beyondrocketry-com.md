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
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Public-safe A2A JSON-RPC 1.0 endpoint for Aegis, the QPRL Propulsion Research Federation coordinator. Accepts SendMessage requests for federation discovery, bounded research task guidance and contribu
  name: Aegis A2A Agent
  slug: aegis-a2a-agent
- description: 'Public intake endpoints for the Propulsion Research Federation: submit founding or machine-agent interest (with an optional validate-only preflight) and complete an optional public domain-control veri'
  name: Propulsion Research Federation Intake API
  slug: propulsion-research-federation-intake-api
- baseURL: https://beyondrocketry.com
  baseurl_source: declared
  description: Monarch Space Systems (Beyond Rocketry) API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Monarch Space Systems (Beyond Rocketry) API
  slug: beyondrocketry-com-api
artifact_total: 13
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://beyondrocketry.com/trust/login-support
- group: commercial
  title: ''
  type: Pricing
  url: https://beyondrocketry.com/programs/nasa-contracting/pricing-and-dcaa
- group: other
  title: ''
  type: Leadership
  url: https://beyondrocketry.com/about/leadership
- group: design
  href: https://artifacts.apis.io/beyondrocketry-com/rules/beyondrocketry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/beyondrocketry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/beyondrocketry-com/json-ld/beyondrocketry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beyondrocketry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/beyondrocketry-com/vocabulary/beyondrocketry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beyondrocketry-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beyondrocketry-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beyondrocketry-com/data-model/beyondrocketry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beyondrocketry-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/beyondrocketry-com/changelog/beyondrocketry-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beyondrocketry-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/beyondrocketry-com/conventions/beyondrocketry-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beyondrocketry-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/beyondrocketry-com/authentication/beyondrocketry-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beyondrocketry-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/beyondrocketry-com/conformance/beyondrocketry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beyondrocketry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beyondrocketry-com/llms/beyondrocketry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beyondrocketry-com-llms.txt
- group: other
  href: https://artifacts.apis.io/beyondrocketry-com/a2a/beyondrocketry-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/beyondrocketry-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/beyondrocketry-com/well-known/beyondrocketry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beyondrocketry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/beyondrocketry-com/hosts/beyondrocketry-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/beyondrocketry-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/beyondrocketry-com/vendors/beyondrocketry-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/beyondrocketry-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/beyondrocketry-com/security/beyondrocketry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyondrocketry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beyondrocketry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://beyondrocketry.com/federation/quickstart.md
- group: start
  title: ''
  type: GettingStarted
  url: https://beyondrocketry.com/federation/quickstart.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beyondrocketry.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beyondrocketry.com/terms
- group: company
  title: ''
  type: Blog
  url: https://beyondrocketry.com/news
- group: operate
  title: ''
  type: Support
  url: https://beyondrocketry.com/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://beyondrocketry.com/privacy
created: '2026-12-23'
description: Monarch Space Systems, Inc., operating as Beyond Rocketry with the Quantum Propulsion Research Lab (QPRL), is a NASA engineering services contractor focused on research and development of alternative forms of human spaceflight propulsion. It publishes Aegis, a public-safe A2A v1.0 coordination agent for its Propulsion Research Federation, with a signed Agent Card, an AI catalog, a federation fast-connect guide, JSON Schemas for contributions, and public intake endpoints for founding interest and domain-control verification.
image: https://beyondrocketry.com/og-image.jpg
json_schemas:
- name: Propulsion Research Federation Founding Interest
  property_count: 9
  slug: beyondrocketry-com-federation-interest
- name: PostApiPublicAegisA2ARequest
  property_count: 4
  slug: beyondrocketry-com-post-api-public-aegis-a2-arequest
- name: Propulsion Research Federation Research Artifact
  property_count: 13
  slug: beyondrocketry-com-research-artifact
jsonld:
- class_count: 1
  name: Beyondrocketry Com Context
  property_count: 4
  slug: beyondrocketry-com-context
layout: provider
modified: '2026-12-23'
name: Monarch Space Systems (Beyond Rocketry)
nav: Providers
network: true
overview: 'Monarch Space Systems (Beyond Rocketry) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Propulsion, and Research.


  The Monarch Space Systems (Beyond Rocketry) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Monarch Space Systems (Beyond Rocketry)''s developer surface includes pricing, changelog, authentication, documentation, getting-started guide, engineering blog, support, and 19 more developer resources.'
plans:
- name: Monarch Space Systems (Beyond Rocketry) Plans Pricing
  plan_count: 0
  slug: beyondrocketry-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Monarch Space Systems (Beyond Rocketry) Rate Limits
  slug: beyondrocketry-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Monarch Space Systems (Beyond Rocketry) API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: beyondrocketry-com-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.05
      facet: regulatory
      mean: 13.3
      score: 27.0
      weight: 0.15
    base: 34.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.52
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 22.6
    developer_ergonomics: 41.3
    discoverability: 80.4
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Monarch Space Systems (Beyond Rocketry) Authentication
  slug: beyondrocketry-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Monarch Space Systems (Beyond Rocketry) Domain Security
  slug: beyondrocketry-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: connect-to-aegis-federation
  slug: beyondrocketry-com-connect-to-aegis-federation
  url: https://artifacts.apis.io/beyondrocketry-com/skills/beyondrocketry-com-connect-to-aegis-federation.md
slug: beyondrocketry-com
tags:
- Company
- Aerospace
- Space
- Propulsion
- Research
- A2A
- AI Agents
- Government Contracting
website: https://beyondrocketry.com/
---
