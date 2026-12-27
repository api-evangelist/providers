---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-only integration announced by SimplePractice Enterprise (September 2022) that connects to overlapping SimplePractice provider accounts so that Employee Assistance Programs (EAPs), Managed Care
  name: SimplePractice Enterprise Scheduling API
  provenance: modeled
  slug: simplepractice-enterprise-scheduling-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/simplepractice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simplepractice/conformance/simplepractice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simplepractice-conformance.yml
- group: auth
  href: https://artifacts.apis.io/simplepractice/security/simplepractice-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/simplepractice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplepractice/well-known/simplepractice-secure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepractice-secure-security.txt
- group: auth
  href: https://artifacts.apis.io/simplepractice/well-known/simplepractice-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simplepractice-api-security.txt
- group: agent
  href: https://artifacts.apis.io/simplepractice/well-known/simplepractice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simplepractice-well-known.yml
- group: other
  href: https://artifacts.apis.io/simplepractice/hosts/simplepractice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplepractice-hosts.yml
- group: other
  href: https://artifacts.apis.io/simplepractice/vendors/simplepractice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simplepractice-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.simplepractice.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simplepractice.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.simplepractice.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://www.simplepractice.com/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simplepractice.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simplepractice.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.simplepractice.com/press/
- group: auth
  href: https://artifacts.apis.io/simplepractice/security/simplepractice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simplepractice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplepractice/security/simplepractice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplepractice-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplepractice
- group: company
  title: ''
  type: Website
  url: https://www.simplepractice.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simplepractice
- group: docs
  title: ''
  type: Documentation
  url: https://www.simplepractice.com/press/simplepractice-enterprise-launches-api/
- group: commercial
  href: https://artifacts.apis.io/simplepractice/plans/simplepractice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplepractice-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/simplepractice/finops/simplepractice-finops.yml
  title: ''
  type: FinOps
  url: finops/simplepractice-finops.yml
coverage:
  checked: '2026-12-11'
  detail: The provider only announces a partner-only integration without publishing any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.simplepractice.com/press/simplepractice-enterprise-launches-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-10'
description: SimplePractice is a cloud-based practice management platform and EHR for behavioral and mental health, therapy, and wellness practices, covering scheduling, client management, telehealth, intake and clinical documentation, insurance and superbill billing, and a secure client portal (Client Secure Messaging). As of this cataloging, SimplePractice does NOT publish a public, self-serve developer API - there is no developer portal, no documented REST endpoints, no OpenAPI, and no webhooks for third parties. The only programmatic surface is the partner-only SimplePractice Enterprise scheduling integration, which lets EAPs and Managed Care Organizations view in-network provider availability and request appointments; it is delivered through customized partnerships rather than as public developer documentation. Third-party pages that advertise a "stable SimplePractice REST API" for clients, appointments, notes, or billing are unofficial and not backed by any SimplePractice developer
  program.
finops:
- has_sources: true
  method: generated
  name: SimplePractice Finops
  primary_unit: ''
  service_category: Practice Management and EHR
  slug: simplepractice-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplepractice.png
layout: provider
modified: '2026-07-25'
name: SimplePractice
nav: Providers
network: true
overview: 'SimplePractice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Behavioral Health, Mental Health, Electronic Health Records, Practice Management, and Healthcare.


  SimplePractice''s developer surface includes support, signup flow, pricing, documentation, and 19 more developer resources.'
plans:
- name: SimplePractice Plans Pricing
  plan_count: 5
  slug: simplepractice-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 12.1
      score: 31.3
      weight: 0.15
    base: 23.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.63
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 26.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simplepractice/simplepractice-2026-09-02T155541.png
security:
- kind: domain-security
  name: SimplePractice Domain Security
  slug: simplepractice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SimplePractice Vulnerability Disclosure
  slug: simplepractice-vulnerability-disclosure
  summary_line: no policy recorded
slug: simplepractice
tags:
- Behavioral Health
- Mental Health
- Electronic Health Records
- Practice Management
- Healthcare
- Scheduling
- Telehealth
- HIPAA
- Partner API
website: https://www.simplepractice.com
---
