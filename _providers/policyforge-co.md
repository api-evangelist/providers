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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PolicyForge Agentic Access
  operation_count: 10
  slug: policyforge-co-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- baseURL: https://policyforge.co
  baseurl_source: declared
  description: Record and retrieve user consent for compliance audits
  name: PolicyForge Consent API
  slug: policyforge-co-consent-api
- baseURL: https://policyforge.co
  baseurl_source: declared
  description: Generate, manage, and host compliance policies
  name: PolicyForge Policies API
  slug: policyforge-co-policies-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/policyforge-co/capabilities/policyforge-co-capability-edges.yml
  title: PolicyForge Business Capability Map
  type: CapabilityMap
  url: capabilities/policyforge-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/policyforge-co/agentic-access/policyforge-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/policyforge-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/policyforge-co/plans/policyforge-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/policyforge-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/policyforge-co/rules/policyforge-co-rules.yml
  title: ''
  type: Spectral
  url: rules/policyforge-co-rules.yml
- group: design
  href: https://artifacts.apis.io/policyforge-co/json-ld/policyforge-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/policyforge-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/policyforge-co/vocabulary/policyforge-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/policyforge-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/policyforge-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/policyforge-co/data-model/policyforge-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/policyforge-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/policyforge-co/errors/policyforge-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/policyforge-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/policyforge-co/conformance/policyforge-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/policyforge-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/policyforge-co/llms/policyforge-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/policyforge-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/policyforge-co/well-known/policyforge-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/policyforge-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/policyforge-co/hosts/policyforge-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/policyforge-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/policyforge-co/vendors/policyforge-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/policyforge-co-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PolicyForge
- group: auth
  href: https://artifacts.apis.io/policyforge-co/authentication/policyforge-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/policyforge-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/policyforge-co/security/policyforge-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/policyforge-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://policyforge.co/
- group: docs
  title: ''
  type: Documentation
  url: https://policyforge.co/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://policyforge.co/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://policyforge.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://policyforge.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policyforge.co/terms-of-service-generator
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policyforge.co/privacy-policy-generator
- group: operate
  title: ''
  type: Contact
  url: https://policyforge.co/contact
created: '2026-11-21'
description: PolicyForge provides an AI‑powered platform that generates GDPR, CCPA, and other privacy‑related policies. Users answer a short questionnaire and receive a hosted, version‑controlled policy page that updates with regulatory changes. The service includes a REST API and MCP server for automated policy creation, webhooks for policy events, and tools for cookie scanning and consent management. It offers free and paid plans for startups and enterprises, supporting multiple jurisdictions and languages.
image: https://policyforge.co/og-image.png
json_schemas:
- name: ConsentCreateRequest
  property_count: 6
  slug: policyforge-co-consent-create-request
- name: ConsentRecord
  property_count: 10
  slug: policyforge-co-consent-record
- name: PolicyCreateRequest
  property_count: 17
  slug: policyforge-co-policy-create-request
- name: PolicyDetailResponse
  property_count: 13
  slug: policyforge-co-policy-detail-response
- name: PolicyListResponse
  property_count: 5
  slug: policyforge-co-policy-list-response
- name: PolicyResponse
  property_count: 12
  slug: policyforge-co-policy-response
jsonld:
- class_count: 14
  name: Policyforge Co Context
  property_count: 51
  slug: policyforge-co-context
layout: provider
modified: '2026-11-21'
name: PolicyForge
nav: Providers
network: true
overview: 'PolicyForge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Consent API and Policies API. Tagged areas include Privacy, Artificial Intelligence, Software-as-a-Service, Compliance, and GDPR.


  The PolicyForge catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PolicyForge''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: PolicyForge Plans Pricing
  plan_count: 3
  slug: policyforge-co-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: PolicyForge API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: policyforge-co-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.47
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PolicyForge Authentication
  slug: policyforge-co-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PolicyForge Domain Security
  slug: policyforge-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: policyforge-co-policy-management
  slug: policyforge-co-policy-management
  url: https://artifacts.apis.io/policyforge-co/skills/policyforge-co-policy-management.md
slug: policyforge-co
tags:
- Privacy
- Artificial Intelligence
- Software-as-a-Service
- Compliance
- GDPR
- CCPA
website: https://policyforge.co/
---
