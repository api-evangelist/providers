---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Senior Sign Agentic Access
  operation_count: 21
  slug: senior-sign-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 2
apis:
- baseURL: https://api.seniorsign.com/api/v1
  baseurl_source: declared
  description: The communities API from Senior Sign, for communities.
  name: Senior Sign Communities API
  slug: senior-sign-communities-api
- baseURL: https://api.seniorsign.com/api/v1
  baseurl_source: declared
  description: The companies API from Senior Sign, for companies.
  name: Senior Sign Companies API
  slug: senior-sign-companies-api
- baseURL: https://api.seniorsign.com/api/v1
  baseurl_source: declared
  description: The packets API from Senior Sign, for packets.
  name: Senior Sign Packets API
  slug: senior-sign-packets-api
- baseURL: https://api.seniorsign.com/api/v1
  baseurl_source: declared
  description: The residents API from Senior Sign, for residents.
  name: Senior Sign Residents API
  slug: senior-sign-residents-api
- baseURL: https://api.seniorsign.com/api/v1
  baseurl_source: declared
  description: The users API from Senior Sign, for users.
  name: Senior Sign Users API
  slug: senior-sign-users-api
artifact_total: 21
common:
- group: auth
  href: https://artifacts.apis.io/senior-sign/well-known/senior-sign-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/senior-sign-help-security.txt
- group: agent
  href: https://artifacts.apis.io/senior-sign/agentic-access/senior-sign-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/senior-sign-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/senior-sign/rate-limits/senior-sign-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/senior-sign-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/senior-sign/rules/senior-sign-rules.yml
  title: ''
  type: Spectral
  url: rules/senior-sign-rules.yml
- group: design
  href: https://artifacts.apis.io/senior-sign/json-ld/senior-sign-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/senior-sign-context.jsonld
- group: design
  href: https://artifacts.apis.io/senior-sign/vocabulary/senior-sign-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/senior-sign-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/senior-sign/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/senior-sign/data-model/senior-sign-data-model.yml
  title: ''
  type: DataModel
  url: data-model/senior-sign-data-model.yml
- group: design
  href: https://artifacts.apis.io/senior-sign/conventions/senior-sign-conventions.yml
  title: ''
  type: Conventions
  url: conventions/senior-sign-conventions.yml
- group: start
  href: https://artifacts.apis.io/senior-sign/sandbox/senior-sign-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/senior-sign-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.seniorsign.com/
- group: auth
  href: https://artifacts.apis.io/senior-sign/security/senior-sign-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/senior-sign-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.seniorsign.com/
- group: design
  href: https://artifacts.apis.io/senior-sign/lifecycle/senior-sign-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/senior-sign-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/senior-sign/errors/senior-sign-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/senior-sign-problem-types.yml
- group: design
  href: https://artifacts.apis.io/senior-sign/conformance/senior-sign-conformance.yml
  title: ''
  type: Conformance
  url: conformance/senior-sign-conformance.yml
- group: agent
  href: https://artifacts.apis.io/senior-sign/well-known/senior-sign-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/senior-sign-well-known.yml
- group: other
  href: https://artifacts.apis.io/senior-sign/hosts/senior-sign-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/senior-sign-hosts.yml
- group: build
  href: https://artifacts.apis.io/senior-sign/integrations/senior-sign-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/senior-sign-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/senior-sign/vendors/senior-sign-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/senior-sign-vendors.yml
- group: auth
  href: https://artifacts.apis.io/senior-sign/authentication/senior-sign-authentication.yml
  title: ''
  type: Authentication
  url: authentication/senior-sign-authentication.yml
- group: auth
  href: https://artifacts.apis.io/senior-sign/security/senior-sign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senior-sign-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seniorsign.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.seniorsign.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.seniorsign.com/docs/api/seniorsign-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.seniorsign.com/
- group: start
  title: ''
  type: SignUp
  url: https://api.seniorsign.com/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.seniorsign.com/docs/intro
- group: operate
  title: ''
  type: Support
  url: https://help.seniorsign.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.seniorsign.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seniorsign.com/legal?hsLang=en
- group: auth
  title: ''
  type: Security
  url: https://www.seniorsign.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.seniorsign.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.seniorsign.com/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SeniorSign
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seniorsign
- group: operate
  title: ''
  type: Contact
  url: https://www.seniorsign.com/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.seniorsign.com/legal?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seniorsign.com/legal?hsLang=en
created: '2026-12-23'
description: Senior Sign offers a move‑in platform designed for senior living communities. The software provides compliant move‑in packets, white‑glove onboarding, audits and reporting, and integrates with existing senior‑care systems such as PointClickCare, WelcomeHome, and MatrixCare. It is intended for senior living staff, residents, and families to manage move‑in workflows.
image: https://www.seniorsign.com/hubfs/Thumbnail%20Home%20Page.svg
json_schemas:
- name: models.CommunityPacketsResponse
  property_count: 3
  slug: senior-sign-models-community-packets-response
- name: models.CreateResidentForm
  property_count: 64
  slug: senior-sign-models-create-resident-form
- name: models.CreateResidentPacketForm
  property_count: 2
  slug: senior-sign-models-create-resident-packet-form
- name: models.CreateUserForm
  property_count: 13
  slug: senior-sign-models-create-user-form
- name: models.UpdateResidentForm
  property_count: 64
  slug: senior-sign-models-update-resident-form
- name: models.UpdateUserForm
  property_count: 12
  slug: senior-sign-models-update-user-form
jsonld:
- class_count: 39
  name: Senior Sign Context
  property_count: 134
  slug: senior-sign-context
layout: provider
modified: '2026-12-23'
name: Senior Sign
nav: Providers
network: true
overview: 'Senior Sign publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Communities API, Companies API, Packets API, and 2 more. Tagged areas include Senior Living, Move‑in Platform, Integration, Compliance, and Reporting.


  The Senior Sign catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Senior Sign''s developer surface includes sandbox, authentication, documentation, API reference, signup flow, getting-started guide, support, and 32 more developer resources.'
plans:
- name: Senior Sign Plans Pricing
  plan_count: 0
  slug: senior-sign-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Senior Sign Rate Limits
  slug: senior-sign-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Senior Sign API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 7
  slug: senior-sign-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.08
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 33.1
    developer_ergonomics: 64.5
    discoverability: 76.8
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Senior Sign Authentication
  slug: senior-sign-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Senior Sign Domain Security
  slug: senior-sign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Senior Sign Trust Center
  slug: senior-sign-trust-center
  summary_line: HIPAA, SOC 2
skill_count: 2
skills:
- name: senior-sign-onboard-resident-packet
  slug: senior-sign-onboard-resident-packet
  url: https://artifacts.apis.io/senior-sign/skills/senior-sign-onboard-resident-packet.md
- name: senior-sign-track-resident-packets
  slug: senior-sign-track-resident-packets
  url: https://artifacts.apis.io/senior-sign/skills/senior-sign-track-resident-packets.md
slug: senior-sign
tags:
- Senior Living
- Move‑in Platform
- Integration
- Compliance
- Reporting
- Onboarding
website: https://www.seniorsign.com
---
